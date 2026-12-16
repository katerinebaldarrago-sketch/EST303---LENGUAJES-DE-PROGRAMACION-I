#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

void mostrar(vector<int> a) {
    cout << "[ ";
    for (int x : a) cout << x << " ";
    cout << "]\n";
}

void seleccion(vector<int>& a) {
    int n = a.size();

    for (int i = 0; i < n - 1; i++) {
        int m = i;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = i + 1; j < n; j++) {
            cout << a[j] << " < " << a[m] << "? ";
            if (a[j] < a[m]) {
                m = j;
                cout << "Si, nuevo menor\n";
            } else cout << "No\n";
        }

        if (m != i) {
            cout << "Intercambio datos[" << i << "] con datos[" << m << "]\n";
            swap(a[i], a[m]);
        }

        mostrar(a);
    }
}

void burbuja(vector<int>& a) {
    int n = a.size();

    for (int i = 0; i < n - 1; i++) {
        bool cambio = false;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = 0; j < n - 1 - i; j++) {
            cout << a[j] << " > " << a[j + 1] << "? ";

            if (a[j] > a[j + 1]) {
                swap(a[j], a[j + 1]);
                cambio = true;
                cout << "Si, intercambio\n";
            } else cout << "No\n";

            mostrar(a);
        }

        if (!cambio) break;
    }
}

void insercion(vector<int>& a) {
    for (int i = 1; i < (int)a.size(); i++) {
        int temp = a[i], j = i;

        cout << "\nPasada " << i << " (temp = " << temp << ")\n";

        while (j > 0 && a[j - 1] > temp) {
            cout << a[j - 1] << " > " << temp << ", desplaza\n";
            a[j] = a[j - 1];
            j--;
            mostrar(a);
        }

        a[j] = temp;
        cout << "Inserta en posicion " << j << ": ";
        mostrar(a);
    }
}

void shell(vector<int>& a) {
    int n = a.size();

    for (int gap = n / 2; gap > 0; gap /= 2) {
        cout << "\nIncremento = " << gap << endl;

        for (int i = gap; i < n; i++) {
            int temp = a[i], j = i;

            cout << "\ni = " << i << " (temp = " << temp << ")\n";

            while (j >= gap && a[j - gap] > temp) {
                cout << a[j - gap] << " > " << temp << ", desplaza\n";
                a[j] = a[j - gap];
                j -= gap;
                mostrar(a);
            }

            a[j] = temp;
            cout << "Inserta en posicion " << j << ": ";
            mostrar(a);
        }
    }
}

int particion(vector<int>& a, int inicio, int fin) {
    int pivote = a[fin], i = inicio - 1;

    cout << "\nTramo [" << inicio << ".." << fin
         << "], pivote = " << pivote << ", i = " << i << endl;

    for (int j = inicio; j < fin; j++) {
        cout << "j = " << j << ": " << a[j]
             << " <= " << pivote << "? ";

        if (a[j] <= pivote) {
            i++;
            if (i != j) {
                swap(a[i], a[j]);
                cout << "Si, intercambio\n";
            } else cout << "Si, sin intercambio\n";
        } else cout << "No\n";

        mostrar(a);
    }

    int p = i + 1;
    cout << "P = i + 1 = " << p << endl;

    swap(a[p], a[fin]);

    cout << "Pivote en posicion definitiva: ";
    mostrar(a);

    return p;
}

void quickSort(vector<int>& a, int inicio, int fin) {
    if (inicio < fin) {
        int p = particion(a, inicio, fin);
        quickSort(a, inicio, p - 1);
        quickSort(a, p + 1, fin);
    }
}

int main() {
    int op, n;

    do {
        cout << "\n========== MENU DE ORDENAMIENTO ==========\n";
        cout << "1. Por seleccion\n";
        cout << "2. Burbuja\n";
        cout << "3. Por insercion\n";
        cout << "4. Por insercion con incremento (Shell)\n";
        cout << "5. Ordenamiento rapido (Quick Sort)\n";
        cout << "0. Salir\n";
        cout << "==========================================\n";
        cout << "Elija el metodo: ";
        cin >> op;

        if (op == 0) {
            cout << "\nPrograma finalizado.\n";
            break;
        }

        if (op < 1 || op > 5) {
            cout << "\nOpcion incorrecta.\n";
            continue;
        }

        cout << "\nIngrese la cantidad de elementos: ";
        cin >> n;

        if (n <= 0) {
            cout << "Cantidad no valida.\n";
            continue;
        }

        vector<int> a(n);

        cout << "\nIngrese los datos del arreglo:\n";

        for (int i = 0; i < n; i++) {
            cout << "datos[" << i << "] = ";
            cin >> a[i];
        }

        cout << "\nArreglo inicial: ";
        mostrar(a);

        cout << "\nPRUEBA DE ESCRITORIO\n";

        switch (op) {
            case 1: seleccion(a); break;
            case 2: burbuja(a); break;
            case 3: insercion(a); break;
            case 4: shell(a); break;
            case 5: quickSort(a, 0, n - 1); break;
        }

        cout << "\n========== RESULTADO FINAL ==========\n";
        mostrar(a);

    } while (true);

    return 0;
}
