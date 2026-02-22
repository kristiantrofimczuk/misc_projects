#include <stdio.h>
#include <stdbool.h>
#include <math.h>

#include <glad/glad.h>
#include <GLFW/glfw3.h>

#include "shader.h"
#include "math/linalg.h"
#include "player.h"
#include "cam.h"
#include "input.h"
#include "state.h"
#include "tick.h"

#include "stb_image.h"


void resize_cb(GLFWwindow* window, int width, int height) {
	g_gameState.window.width = width;
	g_gameState.window.height = height;

	glViewport(0, 0, width, height);
}

/*struct Object {
	struct Vec4 pos;
	float scale;

	unsigned int VAO;
	unsigned int shaderProgram;
};*/

int main() {
	printf("Lol!!!!!\n");
	
	glfwInit();
	glfwWindowHint(GLFW_CONTEXT_VERSION_MAJOR, 3);
	glfwWindowHint(GLFW_CONTEXT_VERSION_MINOR, 3);
	glfwWindowHint(GLFW_OPENGL_PROFILE, GLFW_OPENGL_CORE_PROFILE);

	GLFWwindow* window = glfwCreateWindow(g_gameState.window.width, g_gameState.window.height, "Big Chungus", NULL, NULL);

	if (window == NULL) {
		printf("BRUH!!!!!!\n");
		glfwTerminate();
		
		return 1;
	}

	glfwMakeContextCurrent(window);
	glfwSetFramebufferSizeCallback(window, resize_cb);

	glfwSetCursorPosCallback(window, mousePos_cb);
	glfwSetScrollCallback(window, mouseScroll_cb);

	glfwSetInputMode(window, GLFW_CURSOR, GLFW_CURSOR_DISABLED);

	if (!gladLoadGLLoader((GLADloadproc) glfwGetProcAddress)) {
		printf("GLAD bruh!!!!!\n");
		return 1;
	}

	glViewport(0, 0, g_gameState.window.width, g_gameState.window.height);


	
	//
	// Vertices
	//

float vertices[] = {
//      positions             normals              texcoords
	-0.5f, -0.5f, -0.5f,  0.0f,  0.0f, -1.0f,  0.0f, 0.0f,
	 0.5f, -0.5f, -0.5f,  0.0f,  0.0f, -1.0f,  1.0f, 0.0f,
	 0.5f,  0.5f, -0.5f,  0.0f,  0.0f, -1.0f,  1.0f, 1.0f,
	 0.5f,  0.5f, -0.5f,  0.0f,  0.0f, -1.0f,  1.0f, 1.0f,
	-0.5f,  0.5f, -0.5f,  0.0f,  0.0f, -1.0f,  0.0f, 1.0f,
	-0.5f, -0.5f, -0.5f,  0.0f,  0.0f, -1.0f,  0.0f, 0.0f,

	-0.5f, -0.5f,  0.5f,  0.0f,  0.0f, 1.0f,   0.0f, 0.0f,
	 0.5f, -0.5f,  0.5f,  0.0f,  0.0f, 1.0f,   1.0f, 0.0f,
	 0.5f,  0.5f,  0.5f,  0.0f,  0.0f, 1.0f,   1.0f, 1.0f,
	 0.5f,  0.5f,  0.5f,  0.0f,  0.0f, 1.0f,   1.0f, 1.0f,
	-0.5f,  0.5f,  0.5f,  0.0f,  0.0f, 1.0f,   0.0f, 1.0f,
	-0.5f, -0.5f,  0.5f,  0.0f,  0.0f, 1.0f,   0.0f, 0.0f,

	-0.5f,  0.5f,  0.5f, -1.0f,  0.0f,  0.0f,  1.0f, 0.0f,
	-0.5f,  0.5f, -0.5f, -1.0f,  0.0f,  0.0f,  1.0f, 1.0f,
	-0.5f, -0.5f, -0.5f, -1.0f,  0.0f,  0.0f,  0.0f, 1.0f,
	-0.5f, -0.5f, -0.5f, -1.0f,  0.0f,  0.0f,  0.0f, 1.0f,
	-0.5f, -0.5f,  0.5f, -1.0f,  0.0f,  0.0f,  0.0f, 0.0f,
	-0.5f,  0.5f,  0.5f, -1.0f,  0.0f,  0.0f,  1.0f, 0.0f,

	 0.5f,  0.5f,  0.5f,  1.0f,  0.0f,  0.0f,  1.0f, 0.0f,
	 0.5f,  0.5f, -0.5f,  1.0f,  0.0f,  0.0f,  1.0f, 1.0f,
	 0.5f, -0.5f, -0.5f,  1.0f,  0.0f,  0.0f,  0.0f, 1.0f,
	 0.5f, -0.5f, -0.5f,  1.0f,  0.0f,  0.0f,  0.0f, 1.0f,
	 0.5f, -0.5f,  0.5f,  1.0f,  0.0f,  0.0f,  0.0f, 0.0f,
	 0.5f,  0.5f,  0.5f,  1.0f,  0.0f,  0.0f,  1.0f, 0.0f,

	-0.5f, -0.5f, -0.5f,  0.0f, -1.0f,  0.0f,  0.0f, 1.0f,
	 0.5f, -0.5f, -0.5f,  0.0f, -1.0f,  0.0f,  1.0f, 1.0f,
	 0.5f, -0.5f,  0.5f,  0.0f, -1.0f,  0.0f,  1.0f, 0.0f,
	 0.5f, -0.5f,  0.5f,  0.0f, -1.0f,  0.0f,  1.0f, 0.0f,
	-0.5f, -0.5f,  0.5f,  0.0f, -1.0f,  0.0f,  0.0f, 0.0f,
	-0.5f, -0.5f, -0.5f,  0.0f, -1.0f,  0.0f,  0.0f, 1.0f,

	-0.5f,  0.5f, -0.5f,  0.0f,  1.0f,  0.0f,  0.0f, 1.0f,
	 0.5f,  0.5f, -0.5f,  0.0f,  1.0f,  0.0f,  1.0f, 1.0f,
	 0.5f,  0.5f,  0.5f,  0.0f,  1.0f,  0.0f,  1.0f, 0.0f,
	 0.5f,  0.5f,  0.5f,  0.0f,  1.0f,  0.0f,  1.0f, 0.0f,
	-0.5f,  0.5f,  0.5f,  0.0f,  1.0f,  0.0f,  0.0f, 0.0f,
	-0.5f,  0.5f, -0.5f,  0.0f,  1.0f,  0.0f,  0.0f, 1.0f
};

	//unsigned int EBO;
	unsigned int VBO;
	unsigned int crateVAO;

	glGenBuffers(1, &VBO);
	glBindBuffer(GL_ARRAY_BUFFER, VBO);
	glBufferData(GL_ARRAY_BUFFER, sizeof(vertices), vertices, GL_STATIC_DRAW);


	glGenVertexArrays(1, &crateVAO);
	glBindVertexArray(crateVAO);
			glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, sizeof(float) * 8, (void*) 0);
			glEnableVertexAttribArray(0);

			glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, sizeof(float) * 8, (void*) (sizeof(float) * 3));
			glEnableVertexAttribArray(1);

			glVertexAttribPointer(2, 2, GL_FLOAT, GL_FALSE, sizeof(float) * 8, (void*) (sizeof(float) * 6));
			glEnableVertexAttribArray(2);

	unsigned int lightVAO;	
	glGenVertexArrays(1, &lightVAO);
	glBindVertexArray(lightVAO);
			glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, sizeof(float) * 8, (void*) 0);
			glEnableVertexAttribArray(0);

			//glVertexAttribPointer(1, 2, GL_FLOAT, GL_FALSE, sizeof(float) * 5, (void*) (sizeof(float) * 3));
			//glEnableVertexAttribArray(1);


	// Unbind VAO and VBO
	glBindVertexArray(0);
	glBindBuffer(GL_ARRAY_BUFFER, 0);


	//
	// Shaders
	//


	unsigned int crateShaderProgram = createShaderProgram("shaders/crate.vert", "shaders/crate.frag");

	int crateShader_timeLocation = glGetUniformLocation(crateShaderProgram, "time");
	int crateShader_modelLocation = glGetUniformLocation(crateShaderProgram, "model");
	int crateShader_viewLocation = glGetUniformLocation(crateShaderProgram, "view");
	int crateShader_projectionLocation = glGetUniformLocation(crateShaderProgram, "projection");
	//int crateShader_invViewModelLocation = glGetUniformLocation(crateShaderProgram, "invViewModel");

	//int crateShader_objectColorLocation = glGetUniformLocation(crateShaderProgram, "objectColor");
	//int crateShader_lightPosLocation = glGetUniformLocation(crateShaderProgram, "lightPos");
	//int crateShader_lightColorLocation = glGetUniformLocation(crateShaderProgram, "lightColor");

	struct LightLocation crateShader_lightLocation = shaderGetLightLocation(crateShaderProgram, "light");

	struct MaterialLocation crateShader_materialLocation = shaderGetMaterialLocation(crateShaderProgram, "material");



	unsigned int lightShaderProgram = createShaderProgram("shaders/light.vert", "shaders/light.frag");

	int lightShader_timeLocation = glGetUniformLocation(lightShaderProgram, "time");
	int lightShader_modelLocation = glGetUniformLocation(lightShaderProgram, "model");
	int lightShader_viewLocation = glGetUniformLocation(lightShaderProgram, "view");
	int lightShader_projectionLocation = glGetUniformLocation(lightShaderProgram, "projection");


	//
	// Textures
	//

	int texWidth;
	int texHeight;
	int numChannels;

	stbi_set_flip_vertically_on_load(true);


	//
	// Diffuse map
	//

	unsigned int crateDiffuseMap;
	glGenTextures(1, &crateDiffuseMap);
	glBindTexture(GL_TEXTURE_2D, crateDiffuseMap);

	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT);
	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT);

	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR);
	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);

	//unsigned char* crateDiffuseMap_data = stbi_load("assets/AHHH.png", &texWidth, &texHeight, &numChannels, 0);
	unsigned char* crateDiffuseMap_data = stbi_load("assets/container2.png", &texWidth, &texHeight, &numChannels, 0);

	//printf("number of channels: %i\n", numChannels);
	if (!crateDiffuseMap_data) {
		printf("Failed to load crate diffuse map\n");
		glfwTerminate();
		return 1;
	}

	glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, texWidth, texHeight, 0, GL_RGBA, GL_UNSIGNED_BYTE, crateDiffuseMap_data);
	glGenerateMipmap(GL_TEXTURE_2D);

	stbi_image_free(crateDiffuseMap_data);


	//
	// Specular map
	//

	unsigned int crateSpecularMap;
	glGenTextures(1, &crateSpecularMap);
	glBindTexture(GL_TEXTURE_2D, crateSpecularMap);

	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT);
	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT);

	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR);
	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);

	unsigned char* crateSpecularMap_data = stbi_load("assets/container2_specular.png", &texWidth, &texHeight, &numChannels, 0);
	if (!crateSpecularMap_data) {
		printf("Failed to load crate specular map\n");
		glfwTerminate();
		return 1;
	}

	glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, texWidth, texHeight, 0, GL_RGBA, GL_UNSIGNED_BYTE, crateSpecularMap_data);
	glGenerateMipmap(GL_TEXTURE_2D);

	stbi_image_free(crateSpecularMap_data);

	struct Material crateMaterial = {
		.diffuseTexture = {0, crateDiffuseMap},
		.specularTexture = {1, crateSpecularMap},
		.shininess = 32.0f
	};


	glUseProgram(crateShaderProgram);
	shaderSendMaterialSamplers(crateShader_materialLocation, crateMaterial);

	/*
	char* failedMsg = "Failed to load texture.\n";

	int texWidth;
	int texHeight;
	int numChannels; // unused

	stbi_set_flip_vertically_on_load(true);

	unsigned int texture1;
	glGenTextures(1, &texture1);
	glBindTexture(GL_TEXTURE_2D, texture1);

	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT);
	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT);

	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR);
	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);

	unsigned char* data1 = stbi_load("assets/container.jpg", &texWidth, &texHeight, &numChannels, 0);
	
	if (!data1) {
		printf(failedMsg);
		glfwTerminate();
		return 1;
	}

	glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, texWidth, texHeight, 0, GL_RGB, GL_UNSIGNED_BYTE, data1);
	glGenerateMipmap(GL_TEXTURE_2D);

	stbi_image_free(data1);


	unsigned int texture2;
	glGenTextures(1, &texture2);
	glBindTexture(GL_TEXTURE_2D, texture2);

	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT);
	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT);

	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR);
	glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);

	unsigned char* data2 = stbi_load("assets/awesomeface.png", &texWidth, &texHeight, &numChannels, 0);

	if (!data2) {
		printf(failedMsg);
		glfwTerminate();
		return 1;
	}

	glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, texWidth, texHeight, 0, GL_RGBA, GL_UNSIGNED_BYTE, data2);
	glGenerateMipmap(GL_TEXTURE_2D);

	stbi_image_free(data2);
	*/


	/*struct Object objects[2] = {
		{
			.pos = {0.0f, 0.0f, 0.0f, 1.0f},
			.scale = 1.0f,
			.VAO = crateVAO,
			.shaderProgram = crateShaderProgram
		},

		{
			.pos = {1.0f, 1.0f, 2.0f, 1.0f},
			.scale = 0.25f,
			.VAO = lightVAO,
			.shaderProgram = lightShaderProgram
		}
	};*/

	//struct Vec4 objectColor = {1.0f, 0.5f, 0.31f, 1.0f};
	struct Vec4 lightPos = {1.0f, 1.0f, 2.0f, 1.0f};
	//struct Vec4 lightColor = {1.0f, 1.0f, 1.0f, 1.0f};
	


	struct Player player = {
		.pos = {0.0f, -1.25f, 5.0f, 1.0f},
		.previousPos = {0.0f, 0.0f, 5.0f, 1.0f},
		.yaw = 0.0f,
		.pitch = 0.0f
	};




	//
	// Rendering
	//

	struct Cam camera = {
		.pos = {0.0f, 0.0f, 0.0f, 1.0f},
		.yaw = 0.0f,
		.pitch = 0.0f,

		.scale = 1.0f,
		.fov = 90.0f * M_PI / 180.0f,

		.znear = 0.1f,
		.zfar = 100.0f
	};

	Cam_syncWithPlayer(&camera, player);

	//glPolygonMode(GL_FRONT_AND_BACK, GL_LINE);
	glEnable(GL_DEPTH_TEST);

	//int uniformTimeLocation = glGetUniformLocation(shaderProgram, "time");
	//int uniformResolutionLocation = glGetUniformLocation(shaderProgram, "resolution");

	/*int texture1Location = glGetUniformLocation(shaderProgram, "texture1");
	int texture2Location = glGetUniformLocation(shaderProgram, "texture2");*/

	//int transformLocation = glGetUniformLocation(shaderProgram, "transform");

	/*glUseProgram(shaderProgram);
	glUniform1i(texture1Location, 0);
	glUniform1i(texture2Location, 1);*/

	while(!glfwWindowShouldClose(window)) {
		processInput(window);
	
		Player_updateRotation(&player);		
		Cam_updateFOV(&camera);

		// TODO: 20 times per second, or something

		float time = glfwGetTime();	
		if (time - g_gameState.lastTickTime >= 1.0f / g_gameState.ticksPerSecond) {
			tick(&player);
		}


		//Cam_syncWithPlayer(&camera, player);
		Cam_lerpToPlayer(&camera, player, 1.0f);
		//printf("cam yaw: %f, pitch: %f\n", camera.yaw, camera.pitch);

		struct Mat4 viewMat;
		Cam_makeView(&viewMat, camera);
		
		struct Mat4 projMat;
		Mat4_makePerspective(&projMat, camera.fov, (float)g_gameState.window.width / (float)g_gameState.window.height, camera.znear, camera.zfar);

		struct Mat4 viewProjection;
		Mat4_compose(&viewProjection, &projMat, &viewMat);



		//glClearColor(0.0f, 0.0f, 0.5f, 1.0f);
		glClearColor(0.1f, 0.1f, 0.1f, 1.0f);
		//glClearColor(0.0f, 0.0f, 0.0f, 1.0f);
		//glClearColor(50.0f / 255.0f, 168.0f / 255.0f, 82.0f / 255.0f, 1.0f);
		glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT);

		//glClear(GL_DEPTH_BUFFER_BIT);


		{
			struct Mat4 modelMat;
			Mat4_makeUniformScale(&modelMat, 0.25f);
			Mat4_translate(&modelMat, lightPos.x, lightPos.y, lightPos.z);

			glUseProgram(lightShaderProgram);

			glUniformMatrix4fv(lightShader_modelLocation, 1, GL_FALSE, (float*)modelMat.m);
			glUniformMatrix4fv(lightShader_viewLocation, 1, GL_FALSE, (float*)viewMat.m);
			glUniformMatrix4fv(lightShader_projectionLocation, 1, GL_FALSE, (float*)projMat.m);
			glUniform1f(lightShader_timeLocation, time);


			glBindVertexArray(lightVAO);
			glDrawArrays(GL_TRIANGLES, 0, 36);
		}	
		
		{
			struct Mat4 modelMat;
			Mat4_makeIdentity(&modelMat);

			struct Mat4 MVP;
			Mat4_compose(&MVP, &viewProjection, &modelMat);
			
			glUseProgram(crateShaderProgram);

			glUniformMatrix4fv(crateShader_modelLocation, 1, GL_FALSE, (float*)modelMat.m);
			glUniformMatrix4fv(crateShader_viewLocation, 1, GL_FALSE, (float*)viewMat.m);
			glUniformMatrix4fv(crateShader_projectionLocation, 1, GL_FALSE, (float*)projMat.m);
			glUniform1f(crateShader_timeLocation, time);

			//glUniform3f(crateShader_objectColorLocation, objectColor.x, objectColor.y, objectColor.z);
			//glUniform3f(crateShader_lightPosLocation, lightPos.x, lightPos.y, lightPos.z);
			//glUniform3f(crateShader_lightColorLocation, lightColor.x, lightColor.y, lightColor.z);
			
			struct Light light = {
				.pos = {lightPos.x, lightPos.y, lightPos.z, 1.0f},

				.ambient = {0.2f, 0.2f, 0.2f, 1.0f},
				.diffuse = {0.5f, 0.5f, 0.5f, 1.0f},
				.specular = {1.0f, 1.0f, 1.0f, 1.0f}
			};

			/*struct Material material = {
				.ambient = {0.1f, 0.0f, 0.0f, 1.0f},
				.diffuse = {0.5f, 0.0f, 0.0f, 1.0f},
				.specular = {0.7f, 0.6f, 0.6f, 1.0f},
				.shininess = 0.25f * 32.0f
			};*/

			// from learnopengl
			/*struct Material material = {
				.ambient = {1.0f, 0.5f, 0.31f, 1.0f},
				.diffuse = {1.0f, 0.5f, 0.31f, 1.0f},
				.specular = {0.5f, 0.5f, 0.5f, 1.0f},
				.shininess = 32.0f
			};*/
			shaderSendLight(crateShader_lightLocation, light);


			activateTexture(crateMaterial.diffuseTexture);
			activateTexture(crateMaterial.specularTexture);
			shaderSendMaterial(crateShader_materialLocation, crateMaterial);


			glBindVertexArray(crateVAO);
			glDrawArrays(GL_TRIANGLES, 0, 36);
		}


		glfwSwapBuffers(window);
		glfwPollEvents();
	}


	glfwTerminate();
	return 0;
}

