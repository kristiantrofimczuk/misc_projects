c.width|=0
x.fillStyle=`hsl(200,100%,75%`
x.fillRect(0,0,1920,1080)

//c.style="cursor:none"

const r = Math.random
const TAU = Math.PI*2

if(!t){

camera = {
	pos: {x:0, y:2, z:0},
    rot: {pitch:0, yaw:0},
    fov: 100
}

objects = {}

let plane={name:"ground", pos: {x: 0, y: 0, z: 30}, points: []}
for (let i=5e3;i--;){
plane.points.push({x:(r()*2-1)*30, y:0, z:(r()*2-1)*20, color: R(0,255/3,255)})
}

objects[plane.name] = plane


let piss = {name:"piss", pos: {x: 0, y: 0, z: 30}, points: []}

let off = new OffscreenCanvas(200,200)
let ox = off.getContext("2d")

ox.font = "150px Arial"
ox.textBaseline="top"


let text = ":3"
for(let ic in text) {
ic = +ic

let char = text[ic]

let txm = ox.measureText(char)
let txw = txm.width
let txh = txm.actualBoundingBoxDescent


ox.clearRect(0,0,200,200)
ox.fillText(char,0,0)

for(let i = 10_000;i--;){

let X = r()*200
let Y = r()*200

let data = ox.getImageData(X, Y, 1, 1).data
if(data[3]>0) {
piss.points.push(
	{
    	x: ((0.5+ic) - text.length/2)*10 + (X-txw/2)/10,
        y: ((txh-Y))/10,
        z: r()*2-1,
        smush_dir: r()*Math.PI*2,
        color: R(0,155)
	}
)

}

}

}

objects[piss.name]=piss



//
// CONTROLS
//

onkeydown=e=>{
let dir;

if (e.key == "w") { dir = {x:C(Math.PI/2 + camera.rot.yaw), z:S(Math.PI/2 + camera.rot.yaw)} }
if (e.key == "s") { dir = {x:-C(Math.PI/2 + camera.rot.yaw), z:-S(Math.PI/2 + camera.rot.yaw)} }

if (e.key == "a") { dir = {x:C(camera.rot.yaw + Math.PI), z:S(camera.rot.yaw + Math.PI)} }
if (e.key == "d") { dir = {x:C(camera.rot.yaw), z:S(camera.rot.yaw)} }

if(dir){
camera.pos.x += dir.x
camera.pos.z += dir.z
}

if (e.key == "q") { camera.pos.y -= 1 }
if (e.key == "e") { camera.pos.y += 1 }


if (e.key == "ArrowLeft") { camera.rot.yaw += TAU/100 }
if (e.key == "ArrowRight") { camera.rot.yaw -= TAU/100 }

if (e.key == "ArrowDown") { camera.rot.pitch += TAU/100 }
if (e.key == "ArrowUp") { camera.rot.pitch -= TAU/100 }

if (e.key == "[") { camera.fov -= 1 }
if (e.key == "]") { camera.fov += 1}
}


onclick=_=>{c.requestPointerLock()}

onmousemove=e=>{
camera.rot.yaw -= e.movementX/100
camera.rot.pitch += e.movementY/100
}



//
// FUNCTIONS
//


rotate_xz = function(p,amount) {
	let ang_xz = Math.atan2(p.z, p.x)
    let len_xz = Math.hypot(p.x, p.z)
	return {
    	x: C(ang_xz + amount) * len_xz,
        y: p.y,
        z: S(ang_xz + amount) * len_xz
    }
}

rotate_yz = function(p,amount){
	let ang_yz = Math.atan2(p.z, p.y)
    let len_yz = Math.hypot(p.y, p.z)
    return {
    	x: p.x,
        y: C(ang_yz + amount) * len_yz,
        z: S(ang_yz + amount) * len_yz
    }
}


w=m=>Math.abs((m+.5)%2-1);
w2=(m,f)=>w(m) + w(m*f)/f;
w3=(m,f)=>w2(m,f)*2-1;

lerp=(A,B,m)=>A+m*(B-A)

} // if(!t)




//x.fillStyle=R(0,0,0,.3)
//t/=2
//let FOV = 100+(S(t*3)-S(t*t)/5)*(15+1.3*t)
//let FOV = 100 + ( (S(t*TAU*3)-t*TAU*3)/TAU )*5
//let FOV = 100 + (w3(t,8)-.3)*50

let projected_points = []


let piss = objects.piss

let pissY=Math.abs(S(t*5/1.25)*15)-15

piss.pos.y = pissY

for(let [_, obj] of Object.entries(objects)){
for (let p of obj.points){


	let p_rotated = p
    
    if(obj.name == "piss") {
		//p_rotated = rotate_yz(rotate_xz(p, t), t*2)
        //p_rotated=rotate_xz(p, (S(t*5)-t*5)/5)
        p_rotated=rotate_xz(p, t/5)
	}
    
    
	//let p_rotated = rotate_xz(p,0.5)
	//p_rotated = rotate_yz(p_rotated, -0.6)


	let Y_world = obj.pos.y + p_rotated.y
    
    let smush_vec;
    if (obj.name == "piss"){
    	let smush = Math.abs(Math.min(Y_world,0))**.5*1.
        smush_vec = {x: C(p.smush_dir)*smush, y: S(p.smush_dir)*smush}
        //smush_vec={x:0,y:0}
        Y_world=Math.max(0,Y_world)+.5
    }

	let p_world = {
    	x: obj.pos.x + p_rotated.x + (obj.name=="piss"?smush_vec.x:0),
        y: Y_world,
        z: obj.pos.z + p_rotated.z + (obj.name=="piss"?smush_vec.y:0)
    }
    
    let p_cammed = p_world
	//p_cammed.y-=6
	//p_cammed = rotate_yz(p_world,S(t*1/1.25)/5)

    p_cammed.x += -camera.pos.x
	p_cammed.y += -camera.pos.y
    p_cammed.z += -camera.pos.z

	p_cammed = rotate_xz(p_cammed, -camera.rot.yaw)
    p_cammed = rotate_yz(p_cammed, -camera.rot.pitch)

	if(p_cammed.z<0){continue}
    
    let tfov = 1/T((camera.fov * Math.PI/180) /2)
    
    //let x_lol = lerp(p_cammed.x * tfov, p_cammed.x * tfov * (1080/1920), w(t))
    //let y_lol = lerp(p_cammed.y * tfov, p_cammed.y * tfov * (1920/1080), w(t+1))
    let p_proj = {
    	x: (p_cammed.x * tfov * (1080/1920)) / p_cammed.z,
        y: (p_cammed.y * tfov) / p_cammed.z,
        z: p_cammed.z / p_cammed.z
    }
    
    let p_screen = {
    	x: (1 + p_proj.x) / 2 * 1920,
        y: (1 + p_proj.y) / 2 * 1080
    }
    
    projected_points.push(
    	{
        	local: p,
            local_rotated: p_rotated,
            world: p_world,
            cammed: p_cammed,
            proj: p_proj,
            screen: p_screen
        }
    )
    
}
}

projected_points.sort(function(a, b) {
	if (a.cammed.z < b.cammed.z) {
    	return 1
    } else {
    	return 0
    }
})
x.fillStyle=R(0,0,0,1)
for (let p of projected_points) {
	x.fillStyle=p.local.color
    
    //let sz = 50+(S(t)/2+.5)*50
	//let sz = 8 - (FOV/180 * 8 - 8/4)
	let sz = 16

    x.fillRect(p.screen.x-sz/2, (1080-p.screen.y)-sz/2, sz, sz)
}

x.fillStyle=R(255,255,255)
x.textBaseline="top"
x.font="2em Arial"
x.fillText(`FOV: ${Math.round(camera.fov)}`,0,0)

x.fillText(`Yaw: ${camera.rot.yaw}, Pitch: ${camera.rot.pitch}`,0,35)

let forward={x: C(Math.PI/2 + camera.rot.yaw), z:S(Math.PI/2 + camera.rot.yaw)}
x.fillText(`Forward X: ${forward.x}, Forward Z: ${forward.z}`,0,70)

x.strokeStyle=R(255)
x.lineWidth=5
x.beginPath()
x.arc(100,1080-100,50,0,TAU)
x.stroke()


x.strokeStyle=R(0,0,255)
x.beginPath()
x.moveTo(100,1080-100)

x.lineTo(100 + forward.x*50,((1080-100) - forward.z*50))
x.stroke()
