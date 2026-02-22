
#define nsin(x) (sin(x)/2.+.5)

void mainImage( out vec4 fragColor, in vec2 fragCoord )
{
    // Normalized pixel coordinates (from 0 to 1)
    vec2 uv = fragCoord.xy - iResolution.xy/2.;
    uv /= iResolution.y;


    float b = float( int(fragCoord.x) ^ int(fragCoord.y) )/900.;
    b = mod(b + iTime, 1.);

    float d = length(uv);
    float s = nsin( atan(uv.y, uv.x) * 5. +d*5. - iTime*9.);

    vec3 col = vec3(0.);

    col += vec3(s)-b;


    col = 1. - pow(col, vec3(1./2.2));
    // Output to screen
    fragColor = vec4(col,1.0);
}

