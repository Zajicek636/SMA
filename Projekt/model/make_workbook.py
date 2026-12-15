import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L
M = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]
R = M['runs']; TH = M['thresholds']
wb = Workbook(); ws = wb.active; ws.title = 'Inputs'
B = Font(bold=True); HDR = PatternFill('solid', fgColor='DDEBF7')
inputs = [
 ('Desk: units per fully used machine / workers', '1,500 / 6', 'SMA-S1 slides 19–22; DSS Data'),
 ('Cabinet: units per fully used machine / workers', '400 / 12', 'SMA-S1 slides 19–22; DSS Data'),
 ('Bill of materials desk (wood kg, metal kg)', '12 / 8', 'DSS Data E15:G16'),
 ('Bill of materials cabinet (wood kg, metal kg)', '24 / 16', 'DSS Data E15:G16'),
 ('Labour per employee and quarter', 'wage index x 480 x 1.05 (training); new hire in hiring quarter: wage index x 480', 'reproduces labour costs Q6–Q12'),
 ('Machine operating cost', 150000, 'per machine used; CZK 150,000; idle-cost sensitivity in scenario I'),
 ('Machine price', 600000, 'Q8 and Q12 investment'),
 ('Sales staff', 150000, 'per quarter, Q5–Q12 exports'),
 ('Market research', 62500, 'paid in Q9, Q11, Q12; 65,000 tariff in scenario J'),
 ('Storage finished goods (CZK/unit) / raw material (CZK/kg)', '10 / 0.5', 'DSS Data F3:F4; SMA-S1 slide 24'),
 ('Stock valuation desk / cabinet / wood / metal', '1,200 / 2,400 / 24 / 15', 'balance sheets Q5–Q12'),
 ('Penalty unmet demand desk / cabinet', '25 / 50', 'SMA-S1 slide 17'),
 ('Material discount', '2 % per material at >= 50,000 kg', 'SMA-S1 slide 24'),
 ('Tax', '40 % of annual operating result; paid next quarter', 'Q8, Q12 tax'),
 ('Prices desk / cabinet', '1,169 / 2,759', 'Q12 decisions'),
 ('Wage index / training', '117 / yes', 'Q12 decisions'),
 ('Our share of market/5: central desk / cabinet', '1.57 / 0.80', 'Q12 ratios (Table 3)'),
 ('Our share of market/5: pessimistic desk / cabinet', '1.17 / 0.73', 'Q9; Q9–Q11 average'),
 ('Material prices Q13 / Q14 / Q15+ (wood, metal CZK/kg)', '26.4, 18.9 / 18.0, 18.9 / 23.1, 15.64', 'purchased forecasts; Q5–Q12 average'),
 ('Opening Q13', 'stock 3,140 desks, 812 cabinets, 20,000 kg wood, 20,000 kg metal; cash 2,888,014; tax payable 1,232,848.4; 36 employees; 5 machines; equity 14,151,965.6', 'Q12 export'),
]
ws.append(['Input', 'Value', 'Source']); [setattr(c, 'font', B) for c in ws[1]]
for r in inputs: ws.append(list(r))
ws.append([]); ws.append(['Thresholds']); ws.cell(ws.max_row, 1).font = B
for k, v in TH.items(): ws.append([k, v])
ws.append([]); ws.append(['Reproduce: python financial_model.py (writes model_results.json); then python make_workbook.py model_results.json financial_model.xlsx'])
ws.column_dimensions['A'].width = 52; ws.column_dimensions['B'].width = 60; ws.column_dimensions['C'].width = 45

S = wb.create_sheet('Summary')
keys = ['cc_total', 'op_total', 'tax_y3', 'tax_y4', 'net_total', 'min_cash', 'end_cash', 'end_equity', 'served_weighted_14_20', 'servedD_min_14_20', 'unsold_avg_14_20', 'op_per_machine_y3', 'op_per_machine_y4', 'op_margin_y3', 'op_margin_y4', 'pi_min', 'pi_margin_min', 'hires', 'invest']
S.append(['Scenario'] + keys); [setattr(c, 'font', B) for c in S[1]]
for name, run in R.items(): S.append([name] + [run['summary'].get(k) for k in keys])
S.column_dimensions['A'].width = 34

cols = ['q', 'demD', 'demC', 'offD', 'offC', 'soldD', 'soldC', 'unD', 'unC', 'prodD', 'prodC', 'used', 'installed', 'employees', 'active', 'workers_used', 'hire', 'invest', 'wi', 'pi', 'market_pi',
        'buyW', 'buyM', 'pW', 'pM', 'gross_mat', 'discount', 'mat', 'revenue', 'labour', 'mach_cost', 'recruit_extra', 'research', 'penalty', 'storage', 'cash_contrib', 'd_stock', 'op', 'tax_accr', 'tax_paid', 'cash',
        'endD', 'endC', 'wood', 'metal', 'stockP', 'stockR', 'assets', 'equity', 'served']
for name, run in R.items():
    w = wb.create_sheet(name[:31])
    w.append(cols + ['check_cash_contrib (formula)', 'check_op (formula)', 'check_cash (formula)'])
    for c in w[1]: c.font = B; c.fill = HDR; c.alignment = Alignment(wrap_text=True)
    ci = {c: i + 1 for i, c in enumerate(cols)}
    for i, r in enumerate(run['rows']):
        rr = i + 2
        w.append([r[c] for c in cols])
        col = lambda k: f'{L(ci[k])}{rr}'
        # cash contribution = revenue - material - labour - machines - recruit surcharge - research - sales staff - penalty - storage
        w.cell(rr, len(cols) + 1, f"={col('revenue')}-{col('mat')}-{col('labour')}-{col('mach_cost')}-{col('recruit_extra')}-{col('research')}-150000-{col('penalty')}-{col('storage')}-{col('cash_contrib')}")
        w.cell(rr, len(cols) + 2, f"={col('cash_contrib')}+{col('d_stock')}-{col('op')}")
        prev = '2888014' if rr == 2 else f'{L(ci["cash"])}{rr-1}'
        w.cell(rr, len(cols) + 3, f"={prev}+{col('cash_contrib')}-{col('invest')}-{col('tax_paid')}-{col('cash')}")
    w.freeze_panes = 'B2'
    w.append([]); w.append(['Check columns must be 0 (rounding < 1 CZK). alloc per quarter: ' + ' | '.join(f"Q{r['q']}: " + ', '.join(f'{a[0]} {a[1]}' for a in r['alloc']) for r in run['rows'])])
wb.save(out); print('saved', out)
