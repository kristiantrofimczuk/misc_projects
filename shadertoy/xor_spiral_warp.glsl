
#define nsin(x) (sin(x)/2.+.5)

void mainImage( out vec4 fragColor, in vec2 fragCoord )
{

    vec2 uvt = fragCoord.xy / iResolution.xy;


    // Normalized pixel coordinates (from 0 to 1)
    vec2 uv = fragCoord.xy - iResolution.xy/2.;
    uv /= iResolution.y;


    float b = float( int(fragCoord.x) ^ int(fragCoord.y) )/900.;
    b = mod(b + iTime, 1.);

    float d = length(uv);
    
    uv += vec2(b*2.-1.)*vec2(cos(iTime), sin(d));
    float s = nsin( atan(uv.y, uv.x) * 5. +d*5. - iTime*9.);

    vec3 col;

    col = vec3(s);


    col /= sin(vec3(1.,2.,434.) + texture(iChannel0, uvt).xyz * vec3(1.,2.,33.));

    col = pow(col, vec3(1./2.2));
    // Output to screen
    fragColor = vec4(col,1.0);
}

