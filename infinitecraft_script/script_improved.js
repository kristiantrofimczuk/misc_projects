items=document.getElementsByClassName("mobile-items")[0].children;

onlyWantedItems=false;
wantedItems=[];

arrayRandom=a=>a[Math.random() * a.length | 0];

clickRandom=_=>(onlyWantedItems ? items[arrayRandom(wantedItems)] : arrayRandom(items)).firstElementChild.click();

intervalId=null;
running=false;

START=(msDelay=200)=>{
	if(running){
		clearInterval(intervalId);
		intervalId=setInterval(clickRandom, msDelay);

		console.log(`changing delay to ${msDelay}ms.`);
		return;
	}
	intervalId=setInterval(clickRandom, msDelay);
	running=true;

	console.log(`starting with delay of ${msDelay}ms.`);
}

STOP=_=>{
	if(!running) {
		console.log("already stopped.");
		return;
	}
	clearInterval(intervalId);
	running=false;
}

performFilter=filterFunc=>{
	wantedItems=[];
	for(let i = items.length; i--; filterFunc(itemName) && wantedItems.push(i)){
		var itemName = items[i].firstChild.lastChild.textContent.trim();
	}
}

filterFunc=null;
filterRefreshId=null;

ONLY_WANTED_ITEMS=bool=>{
	if(!filterFunc && bool){
		console.log("there is no function to filter items.");
		return;
	}

	if(onlyWantedItems){
		clearInterval(filterRefreshId);
	}

	if (bool) {
		filterRefreshId=setInterval(_=>performFilter(filterFunc), 1 * 1e3);
	}
	onlyWantedItems=bool;
}

FILTER=f=>{
filterFunc=f;
ONLY_WANTED_ITEMS(true);
}

STATUS=_=>{
let ffsource = filterFunc ? filterFunc.toString() : "<none>";

console.log(`running: ${running}
using only wanted items: ${onlyWantedItems}

filter function source code:
${ffsource}`);
}

/*
 * TO USE:
 * Call the START function, and optionally pass a delay in milliseconds (default 200ms).
 * To stop, call the STOP function.
 *
 * Calling the START function while it is running will restart it with a new delay.
 * example: START(100); START();
 * result: the clicker is running with a delay of 200ms.
 *
 *
 * FILTERS:
 * You can call the FILTER function passing another function as an argument. That function
 * will then be called with the name of an item as its argument, for each item in the game.
 * It must decide whether or not that item should be clicked on, based on the name of the item.
 *
 * example: FILTER(item => item.includes("Spongebob"));
 * result: only items that contain the string "Spongebob" will be clicked on.
 *
 * To change the filter, just call the FILTER function again with a different argument.
 * To enable/disable the filter, call the ONLY_WANTED_ITEMS function with a boolean.
 * The filter will automatically be enabled whenever you call the FILTER function.
 *
 * example: ONLY_WANTED_ITEMS(false);
 * result: filter is no longer being used. it can be reenabled later.
 *
 *
 * STATUS:
 * Call the STATUS function to view information about the script's state.
 */
