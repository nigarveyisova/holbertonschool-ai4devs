#include <stdio.h>

double calculate_percentage(int part, int whole) {
    if (whole == 0) {
        return 0.0;
    }
    return ((double)part / whole) * 100.0;
}

int main(void) {
    int passed = 18;
    int total = 20;
    double pct = calculate_percentage(passed, total);
    printf("Success rate: %.2f%%\n", pct);
    return 0;
}
