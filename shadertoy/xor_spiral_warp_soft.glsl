
#define nsin(x) (sin(x)/2.+.5)

void mainImage( out vec4 fragColor, in vec2 fragCoord )
{

    vec2 uvt = fragCoord.xy / iResolution.xy;


    vec2 uv = fragCoord.xy - iResolution.xy/2.;
    uv /= iResolution.y;



    float d = length(uv);

    
    for (int i = 0; i < 10; i++){
    
    float b = float( (i+int(fragCoord.x)) ^ (i-int(fragCoord.y)) )/900.;
    b = mod(b + iTime, 1.);
    
    uv += vec2(b*2.-1.)/10.;
    
    }



    float s = nsin( atan(uv.y, uv.x) * 5. +d*5. - iTime*9.);

    vec3 col;

    col = vec3(s);


    col = pow(col, vec3(1./2.2));
    // Output to screen
    fragColor = vec4(col,1.0);
}

