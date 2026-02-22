#version 330 core
out vec4 FragColor;

in vec3 FragPos;
in vec3 Normal;
in vec2 TexCoord;

uniform mat4 view;

//uniform vec3 objectColor;
//uniform vec3 lightPos;
//uniform vec3 lightColor;

uniform float time;

struct Material {
	//vec3 ambient;
	//vec3 diffuse;
	sampler2D diffuseSampler;
	sampler2D specularSampler;
	float shininess;
};

struct Light {
	vec3 pos;

	vec3 ambient;
	vec3 diffuse;
	vec3 specular;
};

uniform Material material;
uniform Light light;

void main() {

	// we doing it in view space...
	vec3 lightPosView = (view * vec4(light.pos, 1.)).xyz;
	vec3 lightDir = normalize(FragPos - lightPosView);

	vec3 norm = normalize(Normal);

	vec3 diffuseMap = texture(material.diffuseSampler, TexCoord).xyz;
	vec3 ambient = light.ambient * diffuseMap;


	vec3 diffuse = max(dot(-lightDir, norm), 0.) * light.diffuse * diffuseMap;

	// since it's in view space, there is no need to do something like `FragPos - camPos`
	vec3 viewDir = normalize(FragPos);
	vec3 reflectDir = reflect(-lightDir, norm);

	vec3 specularMap = texture(material.specularSampler, TexCoord).xyz;
	vec3 specular = pow(  max(dot(viewDir, reflectDir), 0.)  , material.shininess) * light.specular * specularMap;


	vec3 col = ambient + diffuse + specular;

	//col += vec3(0., pow(length(FragPos)/5., 5.), 0.);

	col = pow(max(col, 0.), vec3(1./2.2));
	FragColor = vec4(col, 1.);
}

