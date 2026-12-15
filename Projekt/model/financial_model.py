"""Quarterly model Q13-Q20 for Sofa So Good.
All rules were verified against the Q5-Q12 exports (see revision_log.md):
  labour = trained employees * WI * 480 * 1.05 + new hires (hire quarter) * WI * 480
  machine operating cost = 150,000 per machine used in production
  operating result (game P&L) = cash operating contribution - (opening - closing) stock value
      stock valuation: desk 1,200, cabinet 2,400, wood 24/kg, metal 15/kg
  storage = 10 per finished unit + 0.5 per kg of raw material at quarter end
  tax = 40 % of the annual (Q13-16, Q17-20) operating result incl. extraordinary items, paid next quarter
"""
import json, copy

PROD = {250: (125, 1, 25, 2), 500: (400, 2, 75, 4), 750: (675, 3, 125, 6), 1000: (950, 4, 200, 8),
        1250: (1225, 5, 275, 10), 1500: (1500, 6, 400, 12)}
BOM = {'D': (12, 8), 'C': (24, 16)}
VAL = {'D': 1200, 'C': 2400, 'W': 24, 'M': 15}
MACH_OP, MACH_INV, SALES_STAFF, RESEARCH = 150000, 600000, 150000, 62500
ST_P, ST_M, OOS = 10, 0.5, {'D': 25, 'C': 50}
TAX = 0.40
SEAS = {1: ((19187 + 16308 + 17932) / 3, (5266 + 3939 + 4436) / 3),
        2: ((12194 + 9247 + 10871) / 3, (5948 + 4543 + 5040) / 3),
        3: ((12129 + 9183) / 2, 5128.0),
        4: ((7487 + 9111) / 2, (8977 + 7363) / 2)}
MKT = {13: (17932, 4436), 14: (10871, 5040)}
for q in range(15, 23):
    MKT[q] = SEAS[(q - 13) % 4 + 1]
MAT = {13: (26.4, 18.9), 14: (18.0, 18.9)}
for q in range(15, 22):
    MAT[q] = (23.1, 15.64)   # Q5-Q12 average actual price
START = dict(invD=3140, invC=812, wood=20000, metal=20000, cash=2888014.0, tax_payable=1232848.4,
             employees=36, wi=117, pi=131, machines=5, equity=14151965.6, buildings=3000000)


def demand(q, sc):
    mD, mC = MKT[q]
    shC = sc.get('shareC_peak', sc['shareC']) if q in sc.get('peakC_q', ()) else sc['shareC']
    return (round(mD * sc['mktD'] / 5 * sc['shareD']), round(mC * sc['mktC'] / 5 * shC))


def price_c(q, sc):
    return sc.get('priceC_peak', sc['priceC']) if q in sc.get('peakC_q', ()) else sc['priceC']


def alloc(needD, needC, machines, workers):
    """desks first (higher contribution per worker), one product per machine, smallest block covering need"""
    out, w, D, C = [], 0, 0, 0
    for prod, need in (('D', needD), ('C', needC)):
        rem = need
        while rem > 0 and len(out) < machines:
            k = 0 if prod == 'D' else 2
            best = None
            for h in sorted(PROD):
                units, wk = PROD[h][k], PROD[h][k + 1]
                if w + wk > workers:
                    break
                best = (h, units, wk)
                if units >= rem:
                    break
            if not best:
                break
            h, units, wk = best
            out.append((prod, h, units, wk)); w += wk; rem -= units
            if prod == 'D': D += units
            else: C += units
    return D, C, w, out


def run(sc, st):
    """sc = scenario (demand, prices, cost paths); st = strategy (hiring / machines)"""
    s = copy.deepcopy(START)
    rows, op_year, new_active_next = [], 0.0, 0
    machines_next = s['machines']
    hired_total, bought = 0, 0
    market_pi = sc.get('market_pi0', 120.0)
    trained_prev = True
    for q in range(13, 21):
        r = {'q': q}
        active = s['employees']  # employees hired in earlier quarters are active; this quarter's hires are added later
        # ---- sales
        dD, dC = demand(q, sc)
        sD, sC = min(s['invD'], dD), min(s['invC'], dC)
        r.update(priceC=price_c(q, sc), demD=dD, demC=dC, offD=s['invD'], offC=s['invC'], soldD=sD, soldC=sC,
                 unD=dD - sD, unC=dC - sC)
        prD, prC = sc['priceD'], price_c(q, sc)
        revenue = sD * prD + sC * prC
        penalty = (dD - sD) * OOS['D'] + (dC - sC) * OOS['C']
        openP = s['invD'] * VAL['D'] + s['invC'] * VAL['C']
        openR = s['wood'] * VAL['W'] + s['metal'] * VAL['M']
        s['invD'] -= sD; s['invC'] -= sC
        # ---- wages / PI
        wi_prev = s['wi']
        if sc.get('wage_rule') and s['pi'] - market_pi < 5:
            s['wi'] += 2
        dwi = s['wi'] - wi_prev
        comp = -5 if s['pi'] < market_pi else 0
        s['pi'] = s['wi'] + dwi + 10 + comp
        r.update(wi=s['wi'], pi=s['pi'], market_pi=round(market_pi, 1))
        market_pi += sc.get('market_pi_step', 0)
        # ---- strategy decisions (hiring now -> active next quarter; machine now -> usable next quarter)
        hire, invest = st['hire'](q, s, sc), 0
        if st['buy'](q, s, sc):
            invest = MACH_INV; bought += 1; machines_next = s['machines'] + 1
        recruit_extra = 5000 * hire if s['pi'] < market_pi else 0
        # ---- production for next quarter's demand with currently active staff and machines
        nD, nC = demand(q + 1, sc)
        needD, needC = max(0, nD - s['invD']), max(0, nC - s['invC'])
        D, C, wused, al = alloc(needD, needC, s['machines'], active)
        used = len(al)
        cw = D * BOM['D'][0] + C * BOM['C'][0]; cm = D * BOM['D'][1] + C * BOM['C'][1]
        bw, bm = max(0, cw - s['wood']), max(0, cm - s['metal'])
        pw, pm = MAT[q]
        pw *= sc.get('mat_factor', 1); pm *= sc.get('mat_factor', 1)
        gw, gm = bw * pw, bm * pm
        disc = (gw * 0.02 if bw >= 50000 else 0) + (gm * 0.02 if bm >= 50000 else 0)
        mat = gw + gm - disc
        s['wood'] += bw - cw; s['metal'] += bm - cm
        # ---- labour: existing trained staff + this quarter's hires (wage only)
        trained = s['employees']
        s['employees'] += hire
        labour = trained * s['wi'] * 480 * 1.05 + hire * s['wi'] * 480
        mach_cost = MACH_OP * (s['machines'] if sc.get('idle_cost') else used)
        s['invD'] += D; s['invC'] += C
        closeP = s['invD'] * VAL['D'] + s['invC'] * VAL['C']
        closeR = s['wood'] * VAL['W'] + s['metal'] * VAL['M']
        storage = (s['invD'] + s['invC']) * ST_P + (s['wood'] + s['metal']) * ST_M
        research = RESEARCH + sc.get('research_extra', 0)
        indirect = research + SALES_STAFF + penalty + storage
        cash_contrib = revenue - mat - labour - mach_cost - recruit_extra - indirect
        op = cash_contrib - (openP - closeP) - (openR - closeR)
        tax_paid = s['tax_payable'] if q in (13, 17) else 0.0
        if q in (13, 17):
            s['tax_payable'] = 0.0
        s['cash'] += cash_contrib - invest - tax_paid
        op_year += op
        tax_accr = 0.0
        if q in (16, 20):
            tax_accr = TAX * max(0.0, op_year)
            s['tax_payable'] = tax_accr
            r['year_op'] = op_year
            op_year = 0.0
        s['equity'] += op - tax_accr
        s['machines'] = machines_next
        new_active_next = hire
        assets = s['buildings'] + MACH_INV * (5 + bought) + closeR + closeP + s['cash']
        r.update(prodD=D, prodC=C, alloc=al, used=used, installed=s['machines'] if not invest else s['machines'] - 1,
                 workers_used=wused, employees=s['employees'], active=active, hire=hire, invest=invest,
                 buyW=bw, buyM=bm, pW=pw, pM=pm, gross_mat=gw + gm, discount=disc, mat=mat,
                 revenue=revenue, labour=labour, mach_cost=mach_cost, recruit_extra=recruit_extra,
                 research=research, penalty=penalty, storage=storage, cash_contrib=cash_contrib,
                 d_stock=(closeP - openP) + (closeR - openR), op=op, tax_accr=tax_accr, tax_paid=tax_paid,
                 cash=s['cash'], endD=s['invD'], endC=s['invC'], wood=s['wood'], metal=s['metal'],
                 stockP=closeP, stockR=closeR, assets=assets, equity=s['equity'], tax_payable=s['tax_payable'],
                 balance_check=round(assets - s['equity'] - s['tax_payable'], 2),
                 served=(sD + sC) / (dD + dC), servedD=sD / dD if dD else 1.0,
                 unsold=((r['offD'] - sD) + (r['offC'] - sC)) / (r['offD'] + r['offC']))
        rows.append(r)
    y3 = sum(x['cash_contrib'] for x in rows[:4]); y4 = sum(x['cash_contrib'] for x in rows[4:])
    o3 = rows[3]['year_op']; o4 = rows[7]['year_op']
    summ = dict(cc_y3=y3, cc_y4=y4, cc_total=y3 + y4, op_y3=o3, op_y4=o4, op_total=o3 + o4,
                tax_y3=rows[3]['tax_accr'], tax_y4=rows[7]['tax_accr'],
                net_total=o3 + o4 - rows[3]['tax_accr'] - rows[7]['tax_accr'],
                min_cash=min(x['cash'] for x in rows), end_cash=rows[-1]['cash'],
                end_cash_after_tax=rows[-1]['cash'] - rows[-1]['tax_payable'],
                end_equity=rows[-1]['equity'], end_stock_units=(rows[-1]['endD'], rows[-1]['endC']),
                end_stockP=rows[-1]['stockP'], invest=sum(x['invest'] for x in rows),
                hires=sum(x['hire'] for x in rows),
                served_avg_14_20=sum(x['served'] for x in rows[1:]) / 7,
                served_weighted_14_20=sum(x['soldD'] + x['soldC'] for x in rows[1:]) / sum(x['demD'] + x['demC'] for x in rows[1:]),
                servedD_min_14_20=min(x['servedD'] for x in rows[1:]),
                unsold_avg_14_20=sum(x['unsold'] for x in rows[1:]) / 7,
                op_per_machine_y3=o3 / 5, op_per_machine_y4=o4 / max(5, 5 + 0),
                op_margin_y3=o3 / sum(x['revenue'] for x in rows[:4]), op_margin_y4=o4 / sum(x['revenue'] for x in rows[4:]),
                pi_min=min(x['pi'] for x in rows), pi_margin_min=min(x['pi'] - x['market_pi'] for x in rows))
    # operating result per installed machine (installed at year end)
    summ['op_per_machine_y4'] = o4 / rows[-1]['installed']
    summ['fg_share_q16'] = rows[3]['stockP'] / rows[3]['assets']
    summ['fg_share_q20'] = rows[7]['stockP'] / rows[7]['assets']
    summ['revenue_total'] = sum(x['revenue'] for x in rows)
    summ['penalty_total'] = sum(x['penalty'] for x in rows)
    return rows, summ


# ---------------- strategies
def no_hire(q, s, sc): return 0
def no_buy(q, s, sc): return False


def uncond_hire(q, s, sc): return 6 if q in (13, 17) else 0
def uncond_buy(q, s, sc): return q == 17


# conditional rule (decision quarter q; research bought in q shows demand of q+2, one item per product).
# A crew hired in q works from q+1 and produces for sale in q+2. The rule compares the contribution that the
# extra capacity would add (units x margin over material and storage, plus the penalty avoided because that
# demand would otherwise stay unserved) with its incremental cost. It must hold for the two researched quarters
# q+1 and q+2 (rolling confirmation), because hired staff are kept (layoffs of more than 5 cost 10 PI points).
THRESH_CREW = None   # desks per quarter, informative (filled from thresholds())
THRESH_MACHINE = None
UNIT_MRG = {'D': 1169 - (12 * 23.1 + 8 * 15.64) - ST_P + OOS['D'], 'C': 2759 - (24 * 23.1 + 16 * 15.64) - ST_P + OOS['C']}


def cap_value(q_sale, sc, workers, machines):
    nD, nC = demand(q_sale, sc)
    D, C, w, al = alloc(nD, nC, machines, workers)
    return D * UNIT_MRG['D'] + C * UNIT_MRG['C'] - MACH_OP * len(al)


def gain(q, s, sc, add_w, add_m):
    return [cap_value(qs, sc, s['employees'] + add_w, s['machines'] + add_m) - cap_value(qs, sc, s['employees'], s['machines'])
            for qs in (q + 1, q + 2) if qs <= 21]


def cond_hire(q, s, sc):
    """T1: hire 6 when the extra crew on existing machines earns more than its wages in both researched quarters"""
    if q >= 19:
        return 0
    g = gain(q, s, sc, 6, 0)
    crew = 6 * s['wi'] * 480 * 1.05
    if all(x > crew for x in g):
        return 6
    # T2 needs a crew together with the machine
    return 6 if cond_buy(q, s, sc) else 0


def cond_buy(q, s, sc):
    """T2: buy a sixth machine (with a crew of 6) when the gain covers crew wages plus the machine price
    spread over the remaining sale quarters, in both researched quarters"""
    if q >= 19 or s['machines'] >= 6:
        return False
    g = gain(q, s, sc, 6, 1)
    sale_quarters = max(1, 21 - (q + 1))
    need = 6 * s['wi'] * 480 * 1.05 + MACH_INV / sale_quarters
    return all(x > need for x in g)


def hire_q15(q, s, sc): return 6 if q == 15 else 0
def buy_q15(q, s, sc): return q == 15


def hire_cab_q14(q, s, sc): return 12 if q == 14 else 0


def four_machines(q, s, sc):
    s['machines'] = min(s['machines'], 4)   # fifth machine kept idle
    return 0


# Central plan: cabinet price CZK 2,800 in the cabinet peak quarters Q16 and Q20, where demand exceeds the 800 cabinets
# that can be supplied; demand share there reduced to 0.69, the ratio observed at CZK 2,789 in Q10 (Table 3).
BASE_PRICE = dict(name='central_2759', mktD=1.0, mktC=1.0, shareD=1.57, shareC=0.80, priceD=1169, priceC=2759)
CENTRAL = dict(BASE_PRICE, name='central', peakC_q=(16, 20), priceC_peak=2800, shareC_peak=0.69)
PESS = dict(CENTRAL, name='pessimistic', shareD=1.17, shareC=0.73)
UPSIDE = dict(CENTRAL, name='upside', mktD=1.60)
STRESS = dict(PESS, name='stress', mat_factor=1.15, wage_rule=True, market_pi0=120.0, market_pi_step=2.7)


def thresholds():
    E = 117 * 480 * 1.05            # cost of a trained employee at WI 117
    hire_q = 117 * 480              # hire-quarter wage (no training, verified Q8)
    mrgD = 1169 - (12 * 23.1 + 8 * 15.64) - ST_P     # material at assumed Q15+ prices, one quarter of storage
    crew_q = 6 * E + MACH_OP        # crew + an otherwise idle machine
    per_q = crew_q / (mrgD + OOS['D'])               # penalty avoided only because demand would be unserved
    # sixth machine bought in Q17: hiring wages Q17, operating Q18-Q20, sales Q19, Q20 (Q20 output sold in Q21)
    fixed = MACH_INV + 6 * hire_q + 3 * crew_q
    within = fixed / (2 * (mrgD + OOS['D']))  # desks per sale quarter needed to recover all costs by Q20 cash
    # Q20 production carried as stock (valued at margin earned in Q21) -> three sale quarters
    horizon = fixed / (3 * (mrgD + OOS['D']))
    # same for a crew alone hired in quarter h with n operating quarters and n-1 sales quarters before Q20 end
    return dict(E=E, hire_q=hire_q, mrgD=mrgD, crew_q=crew_q, per_q=per_q, fixed6=fixed, within6=within, horizon6=horizon)


if __name__ == '__main__':
    T = thresholds()
    THRESH_CREW = int(-(-T['per_q'] // 1))
    THRESH_MACHINE = int(-(-T['horizon6'] // 1))
    out = {'thresholds': T, 'THRESH_CREW': THRESH_CREW, 'THRESH_MACHINE': THRESH_MACHINE, 'runs': {}}
    plan = [
        ('A_central_conditional', CENTRAL, cond_hire, cond_buy),
        ('A0_central_cabinet_2759', BASE_PRICE, cond_hire, cond_buy),
        ('L_central_cabinet_crew_Q14', CENTRAL, hire_cab_q14, no_buy),
        ('M_central_peak_price_demand_minus39', dict(CENTRAL, shareC_peak=0.49), cond_hire, cond_buy),
        ('B_pessimistic_conditional', PESS, cond_hire, cond_buy),
        ('C_central_unconditional', CENTRAL, uncond_hire, uncond_buy),
        ('D_pessimistic_unconditional', PESS, uncond_hire, uncond_buy),
        ('E_central_four_machines', CENTRAL, four_machines, no_buy),
        ('F_upside_conditional', UPSIDE, cond_hire, cond_buy),
        ('G_upside_no_expansion', UPSIDE, no_hire, no_buy),
        ('K_upside_forced_expansion_Q15', UPSIDE, hire_q15, buy_q15),
        ('H_stress_conditional', STRESS, cond_hire, cond_buy),
        ('I_central_idle_cost', dict(CENTRAL, idle_cost=True), cond_hire, cond_buy),
        ('J_central_research65000', dict(CENTRAL, research_extra=2500), cond_hire, cond_buy),
    ]
    import financial_model as m
    m.THRESH_CREW, m.THRESH_MACHINE = THRESH_CREW, THRESH_MACHINE
    for name, sc, h, b in plan:
        rows, summ = m.run(sc, dict(hire=getattr(m, h.__name__), buy=getattr(m, b.__name__)))
        out['runs'][name] = {'scenario': sc, 'rows': rows, 'summary': summ}
        print(f"{name:30} cc {summ['cc_total']:>13,.0f} op {summ['op_total']:>13,.0f} net {summ['net_total']:>13,.0f} "
              f"mincash {summ['min_cash']:>12,.0f} endcash {summ['end_cash']:>12,.0f} equity {summ['end_equity']:>13,.0f} "
              f"hires {summ['hires']} inv {summ['invest']:,.0f} srvW {summ['served_weighted_14_20']:.3f} PImin {summ['pi_min']} margin {summ['pi_margin_min']:.1f}")
        assert all(abs(x['balance_check']) < 1 for x in rows), name
    print({k: round(v, 2) for k, v in T.items()}, THRESH_CREW, THRESH_MACHINE)
    json.dump(out, open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'model_results.json'), 'w'), indent=0, default=float)
