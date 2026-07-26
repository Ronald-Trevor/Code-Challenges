function updateInventory(arr1, arr2) {

    for(let i = 0; i < arr2.length; i++){
        let found = false;

        for(let j = 0; j < arr1.length; j++){
            // Check if inventory exists and increase its quantity
            if(arr1[j][1] === arr2[i][1]){
                arr1[j][0] += arr2[i][0] 
                found = true;
                break;
            }
        }
        //Inventory is not found so we add the entire inventory and its quantity
        if(!found){
            arr1.push(arr2[i]);
        }
    
    }

    //Return a sorted(alphabetically) inventory list 
    return arr1.sort((a,b) => a[1].localeCompare(b[1]));
}

console.log(updateInventory([[21, "Bowling Ball"], [2, "Dirty Sock"], [1, "Hair Pin"], [5, "Microphone"]], [[2, "Hair Pin"], [3, "Half-Eaten Apple"], [67, "Bowling Ball"], [7, "Toothpaste"]]));