#include <iostream>

using namespace std;
	int fibo(int n) {
    	if (n == 0)
    		return 0;
		else if (n <= 1) 
        	return n;
        else
    		return fibo(n - 1) + fibo(n - 2);
}
int main() {
    int n;

    cout << "Ingresa un numero: ";
    cin >> n;
    for (int i = 0; i <= n; i++) {
        cout << fibo(i);
        if (i < n) 
            cout << ", ";
    }

}