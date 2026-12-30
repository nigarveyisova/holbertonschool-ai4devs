function calculateTotal(prices) {
  let total = 0;
  for (let i = 0; i < prices.length; i++) {
    if (prices[i] > 0) {
      total += prices[i];
    }
  }
  return total;
}

const cart = [12.5, 5.0, -2.0, 8.75];
console.log("Total:", calculateTotal(cart));
