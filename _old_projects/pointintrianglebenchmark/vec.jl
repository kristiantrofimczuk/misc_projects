struct Vec{T<:Real}
	x::T
	y::T
	z::T
end
#Vec(x::Real, y::Real) = Vec(promote(x, y, 1)...)
Vec(x::T, y::T) where {T} = Vec(x, y, convert(T, 1))
Vec(w::AbstractRange, h::AbstractRange) = Vec(rand(w), rand(h))

####
# Vec methods
dot(a::Vec, b::Vec) = a.x * b.x + a.y * b.y

# Squared length
lenSqr(v::Vec) = v.x^2 + v.y^2

# Regular length
len(v::Vec) = sqrt(v.x^2 + v.y^2)

dist(a::Vec, b::Vec) = len(b - a)

# Angle from the x axis ranging from 0 ... tau
function positiveAngFromX(v::Vec)
	ang = atan(v.y, v.x)

	return ang < 0 ? 2pi + ang : ang
end

cross(a::Vec, b::Vec) = Vec(
	a.y * b.z - a.z * b.y,
	a.z * b.x - a.x * b.z,
	a.x * b.y - a.y * b.x
)

# Operator overloading
Base.:-(a::Vec, b::Vec) = Vec(a.x - b.x, a.y - b.y)
Base.:+(a::Vec, b::Vec) = Vec(a.x + b.x, a.y + b.y)

Base.:*(v::Vec, s::Real) = Vec(v.x * s, v.y * s)
Base.:/(v::Vec, s::Real) = s == 0 ? Vec(0, 0) : Vec(v.x / s, v.y / s)
