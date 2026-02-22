c.width|=0

const r = Math.random

if(!t){

const X_AXIS = 1
const Y_AXIS = 2
const Z_AXIS = 3

obj = {
	/*pos: {
    	x: 0,
        y: 0,
        z: 25
    },*/
    points: []
}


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
obj.points.push(
	{
    	x: ((0.5+ic) - text.length/2)*10 + (X-txw/2)/10,
        y: ((txh-Y)-txh/2)/10,
        z: r()*2-1
	}
)

}

}

}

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


//let X = -10+t*10
//let Z = 50-t*10

let X = 0
let Z = 25
let Y = Math.abs(S(t*5) * Math.max(0,10-t*5))
for (let p of obj.points){

	let p_rotated = rotate_yz(rotate_xz(p, t*0), t*2*0)

	let p_world = {
    	x: X + p_rotated.x,
        y: -(Y + p_rotated.y),
        z: Z + p_rotated.z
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
    
    //let sz = 1/p_world.z**3
    
    
    //let d = Math.hypot(p.x,p.y,p.z)
    
    //x.fillStyle=`hsla(${d*360+10000},99%,50%,.5`
    //x.fillStyle=R(0,0,0,.3)
    //x.fillStyle=p.color

    //x.beginPath()
    //x.fill(x.arc(p_screen.x, p_screen.y, sz, 0, 7))
    //x.fillRect(p_screen.x-5, p_screen.y-5,10,10)
}

projected_points.sort(function(a, b) {
	if (a.world.z < b.world.z) {
    	return 1
    } else {
    	return 0
    }
})

for (let p of projected_points) {
	x.fillStyle=p.local.color
    
    //let sz = 50+(S(t)/2+.5)*50
	let sz = 4
    x.fillRect(p.screen.x-sz/2, p.screen.y-sz/2, sz, sz)
}
