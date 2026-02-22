def prompt_until_valid(prompt, invalid_response, pred):
    while not pred(inp := input(prompt)):
        print(invalid_response)
    return inp

def lerp(a, b, t): return a + t * (b - a)

def lerp_point(a, b, t):
    return (lerp(a[0], b[0], t), lerp(a[1], b[1], t))

def sequence(*functions):
    def new():
        for f in functions: f()
    return new

