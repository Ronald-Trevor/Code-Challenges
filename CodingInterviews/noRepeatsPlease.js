function permAlone(str) {
    var distinctCount = 0;
    let findPermutations = (string) => {
        if (!string || typeof string !== "string") {
            return "Please enter a string"
        } else if (string.length < 2) {
            return string
        }

        let permutationsArray = []

        for (let i = 0; i < string.length; i++) {
            let char = string[i]

            let remainingChars = string.slice(0, i) + string.slice(i + 1, string.length)

            for (let permutation of findPermutations(remainingChars)) {
                permutationsArray.push(char + permutation)
            }
        }
        return permutationsArray
    }
    let newArray = findPermutations(str);
    for (let item of newArray) {
        let hasAdjacentDuplicate = false;

        for (let i = 0; i < item.length - 1; i++) {
            if (item[i] === item[i + 1]) {
                hasAdjacentDuplicate = true;
                break;
            }
        }

        if (!hasAdjacentDuplicate) {
            distinctCount++;
        }
    }
    return distinctCount
}

console.log(permAlone('aab'));