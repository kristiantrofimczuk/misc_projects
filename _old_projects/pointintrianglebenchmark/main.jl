using Random: shuffle
using Printf: @printf

include("vec.jl")
include("tri.jl")
include("drawScene.jl")

run(`clear`)

# Precompile
@timed 1 + 1
@printf "\0"

# Some config
const W = 0:20
const H = 0:20
const ITERATIONS = 500_000

# Enabling this may cause noise from an addition operation
const shouldCalculateAverages = true

const funcs = shuffle([
	pointInTri_vecTripleProduct,
	pointInTri_hardcodedUp,
	pointInTri_cantelope,
	pointInTri_cantelope_2
])

const point = Vec(W, H)
const tri = Tri_minDistFromAverage(W, H, 6)

#const point = Vec(4, 7)
#const tri = Tri(Vec(1, 1), Vec(0,10), Vec(10,10))
#const tri = Tri(Vec(3, 15), Vec(0,1), Vec(11,1))

const RED    = "\e[0;31m"
const GREEN  = "\e[0;32m"
const BLUE   = "\e[0;34m"
const YELLOW = "\e[0;33m"
const CYAN   = "\e[0;36m"
const PURPLE = "\e[0;35m"
const RESET  = "\e[0m"

#=
Visualize the point and triangle, and whether
or not the functions think the point is in the
triangle.

This also serves to precompile the functions.
=#

sceneWidth = drawScene(tri, point)

for fnc in funcs
	isIn = fnc(tri, point)
	icon =  isIn ? "✅" : "❌"
	toBe = (isIn ? "$(GREEN)IS" : "$(RED)IS NOT") * RESET
	name = string(fnc)
	
	println("$icon $(PURPLE)$(name)$(RESET): the point $toBe in the triangle")
end
println(repeat("=", sceneWidth))
println()

####
# Benchmark phase

println("⏳ Beginning benchmark with $(BLUE)$(ITERATIONS)$(RESET) iterations for each function\n$RESET")

println("Times to do all iterations:")

# list of pairs that encodes a sort of dict
averages = Vector{Pair{String, Float64}}()
for fnc in funcs
	_sum = 0

	if shouldCalculateAverages
		timeData = @timed for i = 1:ITERATIONS
			_sum += (@timed fnc(tri, point)).time
		end
	else
		timeData = @timed for i = 1:ITERATIONS
			fnc(tri, point)
		end
	end

	name = string(fnc)
	@printf "%s%s%s: %s%.12f%s\n" PURPLE name RESET BLUE timeData.time RESET

	push!(averages, name => _sum / ITERATIONS)
end

if shouldCalculateAverages
	println()
	println("Average time to do one iteration:")
	for pair in averages
		name = pair.first
		avg = pair.second
	
		@printf "%s%s%s average: %s%.12f%s\n" PURPLE name RESET BLUE avg RESET
	end
end
