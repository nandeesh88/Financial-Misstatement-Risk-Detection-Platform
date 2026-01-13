
def compute_ratios(row):
    profit_margin = (row['revenue'] - row['expenses']) / row['revenue']
    asset_turnover = row['revenue'] / row['assets']
    leverage_ratio = row['liabilities'] / row['assets']
    return profit_margin, asset_turnover, leverage_ratio
