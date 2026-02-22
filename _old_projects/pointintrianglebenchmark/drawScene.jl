#=
Get the amount of digits to
store a number in base 10

https://pst.klgrth.io/paste/q4pvr/raw
=#
digitCount(x) = x == 0 ? 1 : floor(Int, log10(x) + 1)

#=
Signed distance function (SDF)
to an infinitely thin line

"Segment - exact" from
https://iquilezles.org/articles/distfunctions2d/
=#
function lineSDF(a::Vec, b::Vec, samplePoint::Vec)
	pa::Vec = samplePoint - a
	ba::Vec = b - a

	h = clamp(dot(pa, ba)/lenSqr(ba), 0.0, 1.0)
	return len(pa - ba*h)
end

function drawScene(tri, p)
	lineThreshhold = 0.5

	pointsX = map(v -> v.x, tri.p)
	pointsY = map(v -> v.y, tri.p)

	#=
	the image will be cropped so that
	it's only the minumum size necessary
	=#
	startX = min(pointsX..., p.x)
	startY = min(pointsY..., p.y)

	endX = max(pointsX..., p.x)
	endY = max(pointsY..., p.y)

	dcX = digitCount(endX)
	dcY = digitCount(endY)
	spacesX = repeat(" ", dcX)
	spacesY = repeat(" ", dcY)

	sceneWidth = dcY

	# offset x coords by y coord column width
	print("  " * repeat(" ", dcY))

	# display x coords and record scene width
	for x = startX:endX
		spaceCount = dcX - digitCount(x)
		txt = string(x) * " " * repeat(" ", spaceCount)
		sceneWidth += length(txt)
		
		print(txt)
	end
	println()
	println(repeat("-", sceneWidth))

	for y = startY:endY
		spaceCount = dcY - digitCount(y)
		# display y coord
		print(string(y) * "  " * repeat(" ", spaceCount))
		for x = startX:endX
			v = Vec(x, y)
			txt = " "

			if pointInTri_cantelope_2(tri, v)
				txt = "."
			end
			
			# triangle lines
			SD1 = lineSDF(tri.p[1], tri.p[2], v)
			SD2 = lineSDF(tri.p[2], tri.p[3], v)
			SD3 = lineSDF(tri.p[3], tri.p[1], v)

			if (SD1 < lineThreshhold ||
				SD2 < lineThreshhold ||
				SD3 < lineThreshhold)
				
				txt = "*"
			end

			# triangle vertices
			for i = 1:3
				if v == tri.p[i]
					txt = string(i)
				end
			end

			# the point
			if v == p
				txt = "@"
			end
			
			print(txt * repeat(" ", dcX))
		end
		println()
	end
	return sceneWidth
end
