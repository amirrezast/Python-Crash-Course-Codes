class Fraction:
    def __init__(self, upfirst, upsecond, downfirst, downsecond):
        self.upfirst = upfirst
        self.upsecond = upsecond
        self.downfirst = downfirst
        self.downsecond = downsecond


def fraction_maker(a, frac):
    difference = frac.downfirst**2 - frac.downsecond**2
    new_up = frac.downfirst + frac.downsecond
    
