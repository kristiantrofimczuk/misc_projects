#version 330 core

layout (location = 0) in vec3 aPos;
//layout (location = 1) in vec3 aColor;
layout (location = 1) in vec2 aTexCoord;

out vec3 vertexColor;
out vec2 TexCoord;

uniform mat4 transform;

uniform float time;

void main() {
	//float mv = (sin(time)/2. + .5)/5. + .2;
	//vec3 poslol = aPos + vec3(-fract(time), 0., -5.);
	gl_Position = transform * vec4(aPos, 1.0);

	//vertexColor = vec4(1., .5, 0., 1.);
	//vertexColor = aColor;
	TexCoord = aTexCoord;
}

