from core.mittag_leffler import mittag_leffler

def one_parameter_ml(alpha, z, terms=50):
    return mittag_leffler(alpha, 1, z, terms)
