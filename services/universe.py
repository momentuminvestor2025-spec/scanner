import pandas as pd

NIFTY_500_FALLBACK = [
    ('BSE', 'BSE Ltd', 'Capital Markets'),
    ('TRENT', 'Trent Ltd', 'Retail'),
    ('POLYCAB', 'Polycab India Ltd', 'Cables'),
    ('SOLARINDS', 'Solar Industries India Ltd', 'Defence')
]

def get_universe():
    return pd.DataFrame(NIFTY_500_FALLBACK, columns=['symbol', 'company_name', 'sector'])
