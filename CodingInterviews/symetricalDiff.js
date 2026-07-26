function sym(...args) {
    // Declare an empty array to contains symmetrical values
    let sym_array = [];

    for(let i = 0; i < args.length; i++){
        // Current array is a set to remove duplicates
        const currentArray = [...new Set(args[i])]

        for(let j = 0; j < currentArray.length; j++){
            // Check if currentArray element is in the symmetrical array and dont add it else add it
            if(!sym_array.includes(currentArray[j])){

            sym_array.push(currentArray[j])
            }
            else{
            sym_array = sym_array.filter(item => item !== (currentArray[j]))
            }
        }
    }
    console.log(sym_array.sort((a,b) => a-b))


    return sym_array;
}

sym([1, 2, 3], [5, 2, 1, 4]);