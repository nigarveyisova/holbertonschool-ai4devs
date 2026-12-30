function findMax(numbers) {
  if (!numbers || numbers.length === 0) {
    return null;
  }
  let max = numbers[0];
  for (let i = 1; i < numbers.length; i++) {
    if (numbers[i] > max) {
      max = numbers[i];
    }
  }
  return max;
}

const temps = [-10, -3, -25, -7];
console.log("Max temp:", findMax(temps));
