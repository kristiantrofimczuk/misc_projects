#ifndef SHADER_H
#define SHADER_H

#include <glad/glad.h>

#include "math/linalg.h"

/*
enum shaderFailureReason {
	DID_NOT_FAIL,

	PROGRAM_CREATION_FAILED,
	OPENING_FILE_FAILED,
	ALLOCATION_FAILED,
	SHADER_COMPILATION_FAILED,
	PROGRAM_LINK_FAILED
}
*/

//unsigned int createShaderProgram(int shaderCount, char* shaderPaths[]);

/*unsigned int createShaderProgram(int shaderCount, char* shaderPaths[],
		int infoLogLength, char* shaderInfoLogs[], char programInfoLog[]);
*/

struct Texture {
	int unit;
	GLuint texture;
};

struct Material {
	//struct Vec4 ambient;
	//struct Vec4 diffuse;
	struct Texture diffuseTexture;
	struct Texture specularTexture;
	float shininess;
};

struct MaterialLocation {
	//GLint ambientLocation;
	//GLint diffuseLocation;
	GLint diffuseSamplerLocation;
	GLint specularSamplerLocation;
	GLint shininessLocation;
};

struct Light {
	struct Vec4 pos;

	struct Vec4 ambient;
	struct Vec4 diffuse;
	struct Vec4 specular;
};

struct LightLocation {
	GLint posLocation;

	GLint ambientLocation;
	GLint diffuseLocation;
	GLint specularLocation;
};

void activateTexture(struct Texture texture);

struct MaterialLocation shaderGetMaterialLocation(GLuint shaderProgram, char* name);

void shaderSendMaterialSamplers(struct MaterialLocation materialLocation, struct Material material);
void shaderSendMaterial(struct MaterialLocation, struct Material material);

struct LightLocation shaderGetLightLocation(GLuint shaderProgram, char* name);
void shaderSendLight(struct LightLocation lightLocation, struct Light light);

unsigned int compileShader(char* path, GLenum type);
unsigned int createShaderProgram(char* vsPath, char* fsPath);

#endif

