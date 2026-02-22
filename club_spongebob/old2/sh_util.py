import sh_logging

def lerp(a, b, t):
	return a + t * (b - a)

def lerp_point(pa, pb, t):
    #sh_logging.log(f"lerping from {pa} to {pb} by {t}")
    return (lerp(pa[0], pb[0], t), lerp(pa[1], pb[1], t))
