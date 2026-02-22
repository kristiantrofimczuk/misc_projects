c.width|=0

const r = Math.random

if(!t){

const X_AXIS = 1
const Y_AXIS = 2
const Z_AXIS = 3

objects = {}

let plane={name:"ground", pos: {x: 0, y: 0, z: 30}, points: []}
for (let i=2e3;i--;){
plane.points.push({x:(r()*2-1)*10, y:0, z:(r()*2-1)*10})
}

objects[plane.name] = plane


let piss = {name:"piss", pos: {x: 0, y: 0, z: 0}, points: []}

let off = new OffscreenCanvas(200,200)
let ox = off.getContext("2d")

ox.font = "150px Arial"
ox.textBaseline="top"


let text = "PISS"
for(let ic in text) {
ic = +ic

let char = text[ic]

let txm = ox.measureText(char)
let txw = txm.width
let txh = txm.actualBoundingBoxDescent


ox.clearRect(0,0,200,200)
ox.fillText(char,0,0)

for(let i = 15_000;i--;){

let X = r()*200
let Y = r()*200

let data = ox.getImageData(X, Y, 1, 1).data
if(data[3]>0) {
piss.points.push(
	{
    	x: ((0.5+ic) - text.length/2)*10 + (X-txw/2)/10,
        y: ((txh-Y))/10,
        z: r()*2-1
	}
)

}

}

}

objects[piss.name]=piss

}


function rotate_xz(p,amount) {
	let ang_xz = Math.atan2(p.z, p.x)
    let len_xz = Math.hypot(p.x, p.z)
	return {
    	x: C(ang_xz + amount) * len_xz,
        y: p.y,
        z: S(ang_xz + amount) * len_xz
    }
}

function rotate_yz(p,amount){
	let ang_yz = Math.atan2(p.z, p.y)
    let len_yz = Math.hypot(p.y, p.z)
    return {
    	x: p.x,
        y: C(ang_yz + amount) * len_yz,
        z: S(ang_yz + amount) * len_yz
    }
}



//x.fillStyle=R(0,0,0,.3)

let projected_points = []


let piss = objects.piss
piss.pos.z = 30

let pissY=Math.abs(S(t*5)*5)+-3

let smush = Math.abs(Math.min(pissY,0))

piss.pos.y = pissY

for(let [_, obj] of Object.entries(objects)){
for (let p of obj.points){

	let p_smushed = {
    	x: p.x,
        y: obj.name == "piss" ? Math.max(0,p.y) : p.y,
        z: p.z
    }

	let p_rotated = rotate_yz(rotate_xz(p_smushed, t), t*2)

	//let p_rotated = rotate_xz(p,0.5)
	//p_rotated = rotate_yz(p_rotated, -0.6)



	let p_world = {
    	x: obj.pos.x + p_rotated.x,
        y: -(obj.pos.y + p_rotated.y),
        z: obj.pos.z + p_rotated.z
    }
    
    let p_proj = {
    	x: p_world.x / p_world.z,
        y: p_world.y / p_world.z,
        z: p_world.z / p_world.z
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
            proj: p_proj,
            screen: p_screen
        }
    )
    
}
}

projected_points.sort(function(a, b) {
	if (a.world.z < b.world.z) {
    	return 1
    } else {
    	return 0
    }
})
x.fillStyle=R(0,0,0,1)
for (let p of projected_points) {
	x.fillStyle=p.local.color
    
    //let sz = 50+(S(t)/2+.5)*50
	let sz = 4
    x.fillRect(p.screen.x-sz/2, p.screen.y-sz/2, sz, sz)
}
