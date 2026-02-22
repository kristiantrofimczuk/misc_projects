#version 330 core

out vec4 FragColor;

in vec4 vertexColor;

uniform float time;
uniform vec2 resolution;

void main() {
	//FragColor = vec4(1.0, 0.0, 0.0, 1.0);
	//FragColor = vec4(vertexColor.xy, vertexColor.z + 0.* (sin(time) / 2. + .5), 1.);
	//FragColor = vec4(gl_FragCoord.x/1000., 0., 0., 1.);


	vec2 uv = 2.*(gl_FragCoord.xy - resolution/2.)/resolution.y;
	
	vec2 p1 = vec2(0.5,0.15);
	vec2 p2 = vec2(-0.1,-0.2);

	float a1 = atan(uv.y - p1.y, uv.x - p1.x);
	float d1 = length(uv - p1);

	float a2 = atan(uv.y - p2.y, uv.x - p2.x);
	float d2 = length(uv - p2);

	float b = sin(a1*5. + d1*15. - time*13.) + sin(a2*5. + d2*15. - time*14.);
	b = b / 4. + .5;

	vec3 col = vec3(b,0.,b/2.);


	float spec = normalize(
		vec3(
			length(dFdx(col)),
			length(dFdy(col)),
			.3 / resolution.y
		)
	).z;

	col *= spec*spec + .75;


	//vec3 col = vec3(0., sin(atan(uv.y, uv.x)*5. + length(uv)*15. - time*8.) / 2. + .5, 0.);

	col = pow(col, vec3(1./2.2));

	FragColor = vec4(col, 1.);
}

