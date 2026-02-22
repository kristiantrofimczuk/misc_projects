#version 330 core
out vec4 FragColor;

in vec3 vertexColor;
in vec2 TexCoord;

uniform float time;
//uniform vec2 resolution;

uniform sampler2D texture1;
uniform sampler2D texture2;

vec3 lol(vec2 p) {
	vec2 p2 = floor(p*10.);
	float bright = mod(p2.x + p2.y, 2.);

	return vec3(bright, 0., bright);
}

void main() {
	//FragColor = vec4(1.0, 0.0, 0.0, 1.0);
	//FragColor = vec4(vertexColor.xy, vertexColor.z + 0.* (sin(time) / 2. + .5), 1.);
	//FragColor = vec4(gl_FragCoord.x/1000., 0., 0., 1.);

	//FragColor = vec4(vertexColor, 1.);

	//FragColor = texture(texture1, TexCoord);
	//FragColor = mix(texture(texture1 TexCoord), texture(texture2, TexCoord), .2);


	vec4 crate = texture(texture1, TexCoord);
	vec4 awesome = texture(texture2, TexCoord);

	vec3 col = mix(crate.rgb, awesome.rgb, max(0., awesome.a-.5));

	//vec3 col = lol(TexCoord);



	//vec3 col2 = vec3(sin(atan(gl_FragCoord.y, gl_FragCoord.x) * 5. - time*18.));

	//col = col*col2 + col2/3.;

	//col = pow(col, vec3(1./2.2));
	FragColor = vec4(col, 1.);

	//FragColor = vec4(texture(texture1, TexCoord).rgb, 1.);
	//FragColor = vec4(awesome.rgb, 1.);

	//FragColor = awesome;

}

