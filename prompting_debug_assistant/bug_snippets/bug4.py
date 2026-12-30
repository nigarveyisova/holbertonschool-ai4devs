function findMax(numbers) {
  let max = 0;
  for (let i = 0; i < numbers.length; i++) {
    if (numbers[i] > max) {
      max = numbers[i];
    }
  }
  return max;
}

const temps = [-10, -3, -25, -7];
console.log("Max temp:", findMax(temps));
