
struct Tri
	p::NTuple{3, Vec}
end
Tri(a::Vec, b::Vec, c::Vec) = Tri( (a,b,c) )
Tri(w::AbstractRange, h::AbstractRange) = Tri(Vec(w, h), Vec(w, h), Vec(w, h))

#=
Random tri whose sides must be
at least a certain length
=#
function Tri_minSideLength(w::AbstractRange, h::AbstractRange, minSideLength::Real)
	tri = Tri(w, h)

	if min(
			dist(tri.p[1], tri.p[2]),
			dist(tri.p[2], tri.p[3]),
			dist(tri.p[3], tri.p[1])) < minSideLength
		tri = Tri_minSideLength(w, h, minSideLength)
	end
	return tri
end


#=
Random tri whose vertices' distances from the
average point (center?) of the triangle must
be at least a certain value
=#
function Tri_minDistFromAverage(w::AbstractRange, h::AbstractRange, minDist::Real)	
	tri = Tri(w, h)

	avg = triAveragePoint(tri)

	if min(
			dist(tri.p[1], avg),
			dist(tri.p[2], avg),
			dist(tri.p[3], avg)) < minDist
		tri = Tri_minDistFromAverage(w, h, minDist)
	end
	return tri
end


####
# Tri methods
triAveragePoint(tri::Tri) = sum(tri.p) / 3

function pointInTri_vecTripleProduct(tri::Tri, p::Vec)
	L1 = tri.p[1] - tri.p[2]
	L2 = tri.p[2] - tri.p[3]
	L3 = tri.p[3] - tri.p[1]

	up = cross(L1, L2)

	L1_nrm = cross(L1, up)
	L2_nrm = cross(L2, up)
	L3_nrm = cross(L3, up)

	in1 = dot(L1_nrm, p - tri.p[1])
	in2 = dot(L2_nrm, p - tri.p[2])
	in3 = dot(L3_nrm, p - tri.p[3])

	return in1 >= 0 && in2 >= 0 && in3 >= 0
end

function pointInTri_hardcodedUp(tri::Tri, p::Vec)
	L1 = tri.p[1] - tri.p[2]
	L2 = tri.p[2] - tri.p[3]
	L3 = tri.p[3] - tri.p[1]

	up = Vec(0, 0, 1)

	L1_nrm = cross(L1, up)	 
	L2_nrm = cross(L2, up)
	L3_nrm = cross(L3, up)

	in1 = dot(L1_nrm, p - tri.p[1])
	in2 = dot(L2_nrm, p - tri.p[2])
	in3 = dot(L3_nrm, p - tri.p[3])

	return ((in1 >= 0 && in2 >= 0 && in3 >= 0) ||
			(in1 <= 0 && in2 <= 0 && in3 <= 0)
	)
end

# https://words.dweet.net/post/2w6p
bool(n::Int) = n != 0
function pointInTri_cantelope(tri::Tri, p::Vec)
	P = []
	A = []

	map(function(i)
		n = i[2]

		#P = [P..., atan(p.x - n.x, p.y - n.y)]
		push!(P, atan(p.x - n.x, p.y - n.y) )
	end, enumerate(tri.p))

	sort!(P)
	
	map(function(i)
		ind = i[1]

		if ind > 1
			#A = [A..., P[ind] - P[ind - 1]]
			push!(A, P[ind] - P[ind - 1])
		end
	end, enumerate(P))
	
	P[1] += 2pi
	#A = [A..., P[1] - P[end]]
	push!(A, P[1] - P[end])
	
	return !bool(
		length(
			filter(v -> v > pi, A)
		)
	)
end

# optimized version of `pointInTri_cantelope`
function pointInTri_cantelope_2(tri::Tri, p::Vec)
	P = [
		atan(p.x - tri.p[1].x, p.y - tri.p[1].y),
		atan(p.x - tri.p[2].x, p.y - tri.p[2].y),
		atan(p.x - tri.p[3].x, p.y - tri.p[3].y)
	]
	sort!(P)

	return (P[2] - P[1] <= pi &&
			P[3] - P[2] <= pi &&
			# (x + 2pi <= pi) is the same as (x <= -pi)
			P[1] - P[end] <= -pi)
end

# doesn't work
#
#=function pointInTri_cantelope_2(tri::Tri, p::Vec)
	L1 = tri.p[1] - p
	L2 = tri.p[2] - p
	L3 = tri.p[3] - p

	L1_ang = positiveAngFromX(L1)
	L2_ang = positiveAngFromX(L2) 
	L3_ang = positiveAngFromX(L3)

	a = L2_ang - L1_ang
	c = L3_ang - L2_ang
	# TODO: figure out how to calculate angle difference here
	b = L1_ang - L3_ang

	return a <= pi && b <= pi && c <= pi
end=#
