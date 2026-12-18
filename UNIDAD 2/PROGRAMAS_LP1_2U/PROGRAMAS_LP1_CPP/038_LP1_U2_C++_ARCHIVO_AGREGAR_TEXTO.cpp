#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ofstream salida("datoswii.txt", ios::app);
    if (!salida) {
        cout << "Error";
        return 1;
    }
    salida << "Katerine Angela" << endl;
    salida.close();

    return 0;
}