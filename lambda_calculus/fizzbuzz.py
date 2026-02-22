
succ = lambda n: lambda f: lambda x: f(n(f)(x))

ADD = lambda a: lambda b: a(succ)(b)
MUL = lambda a: lambda b: b(a(succ))(_0)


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


false = lambda x: lambda y: y
true = lambda x: lambda y: x


#AND = lambda a: lambda b: a(b)(false)
#OR = lambda a: lambda b: a(true)(b)
#
#NOT = lambda a: a(false)(true)
#
#NAND = lambda a: lambda b: NOT(AND(a)(b))
#
#XOR = lambda a: lambda b: AND (OR(a)(b)) (NAND(a)(b))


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




divisible_by_3 = lambda n: threestates_is_zero( n(threestates_next)(threestates_zero) )

divisible_by_5 = lambda n: fivestates_is_zero( n(fivestates_next)(fivestates_zero) )

#_9(lambda state: [fivestates_next(state), print(show_fivestates(state))][0])(fivestates_zero)


_10 = succ(_9)
_100 = MUL(_10)(_10)
_99 = ADD (MUL(_9)(_10)) (_9)


output_for_n = lambda n: divisible_by_3(n)(divisible_by_5(n)("FizzBuzz")("Fizz"))(divisible_by_5(n)("Buzz")(show_num(n)))

fizzbuzz = lambda n: [n, print(output_for_n(n))][0]

_100( lambda n: fizzbuzz(succ(n)) )(_0)

