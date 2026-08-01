function pairwise(arr, arg) {
  if(arr.length === 0){
    return 0
  }
  var used = []
  var sum = 0
  for(let i = 0; i<arr.length; i++){
    if(used[i]) continue;
    for (let j=i+1; j<arr.length; j++){
      if(used[j]) continue;
      if (arr[i]+arr[j] === arg){
        sum += i+j;
        used[i]=true;
        used[j]=true;
        break
      }
    }
  }
  return sum;
}

console.log(pairwise([1,4,2,3,0,5], 7)); // returns 11
console.log(pairwise([0,0,0,0,1,1], 1)); // returns 10