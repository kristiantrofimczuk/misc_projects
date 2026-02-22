#version 330 core

layout (location = 0) in vec3 aPos;
layout (location = 1) in vec3 aNormal;
layout (location = 2) in vec2 aTexCoord;

out vec3 FragPos;
out vec3 Normal;
out vec2 TexCoord;

uniform mat4 model;
uniform mat4 view;
uniform mat4 projection;

//uniform mat4 invViewModel;

uniform float time;

void main() {
	gl_Position = projection * view * model * vec4(aPos, 1.0);
	//gl_Position /= gl_Position.w;

	FragPos = (view * model * vec4(aPos, 1.)).xyz;


	// TODO: send inverted mat from cpu instead of calculating here
	// TODO: understand this
	Normal = mat3(transpose(inverse(view * model))) * aNormal;

	TexCoord = aTexCoord;
}

