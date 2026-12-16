#include<iostream>
using namespace std;

int fibo(int n) {
    if (n <= 1) return n;
    return fibo(n - 1) + fibo(n - 2);
}

void imp(int n, int i = 0) {
    if (i > n) return;
    cout << fibo(i) << " ";
    imp(n, i + 1);
}
 
int main() {
    int numero = 10;
    imp(numero);
    return 0;
}