
succ = lambda n: lambda f: lambda x: f(n(f)(x))

_0 = lambda f: lambda x: x
_1 = succ(_0)
_2 = succ(_1)
_3 = succ(_2)
_4 = succ(_3)
_5 = succ(_4)
_6 = succ(_5)
_7 = succ(_6)
_8 = succ(_7)
_9 = succ(_8)


identity = lambda x: x

# creates closure that holds a value
value = lambda v: lambda h: h(v)

# extracts the value
extract = lambda g: g(identity)


# applies a function f to the value inside the container g, and returns it in a new container
apply_to_val = lambda f: lambda g: value(g(f))


# wraps x in a container, applies f to it n times, then unwraps it, producing n as a result
samenum = lambda n: lambda f: lambda x: extract( n(apply_to_val(f))(value(x)) )

# by replacing value(x) with lambda u: x, the first application of f is skipped
#
# assuming inc = apply_to_val(f), it works because:
# inc(value(x)) = value(f x) = lambda h: h(f x)
#
# but using `lambda u: x` makes it behave as follows:
# inc(lambda u: x) = value( (lambda u: x)(f) ) = value(x)
#
# so it skips the first application of f.
pred = lambda n: lambda f: lambda x: extract( n(apply_to_val(f) )(lambda u: x) )


false = lambda x: lambda y: y
true = lambda x: lambda y: x

AND = lambda a: lambda b: a(b)(false)
OR = lambda a: lambda b: a(true)(b)

NOT = lambda a: a(false)(true)

NAND = lambda a: lambda b: NOT(AND(a)(b))

XOR = lambda a: lambda b: AND (OR(a)(b)) (NAND(a)(b))


always_false = lambda u: false


is_zero = lambda n: n(always_false)(true)

is_even = lambda n: n(NOT)(true)


ADD = lambda a: lambda b: a(succ)(b)
MUL = lambda a: lambda b: b(a(succ))(_0)

SUB = lambda a: lambda b: b(pred)(a)


# normally a - b = 0 if a = b
# however since pred(0) is still 0, then
# a - b = 0 if a >= b.
#
# so to handle the case where a >= b, we check that a - b = 0 AND b - a = 0
equal = lambda a: lambda b: AND (is_zero( SUB(a)(b))) (is_zero(SUB(b)(a)))




threestates_zero = lambda zero: lambda one: lambda two: zero
threestates_one  = lambda zero: lambda one: lambda two: one
threestates_two  = lambda zero: lambda one: lambda two: two

# threestates_zero -> threestates_one
# threestates_one  -> threestates_two
# threestates_two  -> threestates_zero
threestates_next = lambda state: state(threestates_one)(threestates_two)(threestates_zero)

threestates_is_zero = lambda state: state(true)(false)(false)


fivestates_zero  = lambda zero: lambda one: lambda two: lambda three: lambda four: zero
fivestates_one   = lambda zero: lambda one: lambda two: lambda three: lambda four: one
fivestates_two   = lambda zero: lambda one: lambda two: lambda three: lambda four: two
fivestates_three = lambda zero: lambda one: lambda two: lambda three: lambda four: three
fivestates_four  = lambda zero: lambda one: lambda two: lambda three: lambda four: four

fivestates_next = lambda state: state(fivestates_one)(fivestates_two)(fivestates_three)(fivestates_four)(fivestates_zero)

fivestates_is_zero = lambda state: state(true)(false)(false)(false)(false)


# for inspecting values
show_num = lambda c: c(lambda x: x + 1)(0)

show_bool = lambda a: a(True)(False)

show_threestates = lambda state: state("zero")("one")("two")

show_fivestates = lambda state: state("zero")("one")("two")("three")("four")



pair = lambda a: lambda b: lambda z: z(a)(b)
fst = lambda p: p(lambda f: lambda s: f)
snd = lambda p: p(lambda f: lambda s: s)




TYPE_NAT = _1
TYPE_INT = _2
TYPE_LIS = _3
typed_value = lambda ty: lambda val: pair(ty)(val)



#mystate = fivestates_zero
#
#print( show_fivestates(mystate) )
#for i in range(10):
#    mystate = fivestates_next(mystate)
#    print( show_fivestates(mystate) )

#print( show_bool(is_zero(_0)) )
#print( show_bool(is_zero(_2)) )
#print( show_bool(AND(true)(true)) )
#print( show_bool(OR(false)(true)) )
#print( show_bool(XOR(true)(true)) )
#print( show_bool(is_even(_2)) )

#print( show_num(SUB(_5)(_3)) )
#print( show_bool(equal(_1)(_1)) )
