#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>

using namespace std;

const string ARCHIVO = "notas.txt";

// Lee una linea completa; si se cierra la entrada, termina el programa
string leerLinea(const string &mensaje) {
    string texto;
    cout << mensaje;
    if (!getline(cin, texto)) {
        cout << endl;
        exit(0);
    }
    return texto;
}

// Pide un texto no vacio
string leerTexto(const string &mensaje) {
    string texto;
    do {
        texto = leerLinea(mensaje);
    } while (texto.empty());
    return texto;
}

// Pide un numero dentro de un rango
double leerNumero(const string &mensaje, double minimo, double maximo) {
    while (true) {
        stringstream ss(leerLinea(mensaje));
        double valor;
        char sobra;
        if (ss >> valor && !(ss >> sobra) && valor >= minimo && valor <= maximo)
            return valor;
        cout << "Dato no valido. Ingresa un valor entre "
             << minimo << " y " << maximo << endl;
    }
}

// Pide un numero entero dentro de un rango
int leerEntero(const string &mensaje, int minimo, int maximo) {
    while (true) {
        double valor = leerNumero(mensaje, minimo, maximo);
        if (valor == static_cast<int>(valor))
            return static_cast<int>(valor);
        cout << "Debe ser un numero entero" << endl;
    }
}

bool tieneDatos() {
    ifstream archivo(ARCHIVO);
    return archivo && archivo.peek() != ifstream::traits_type::eof();
}

void escribirCabecera(ofstream &archivo) {
    archivo << left << setw(20) << "Nombres"
            << setw(15) << "A. Paterno"
            << setw(15) << "A. Materno"
            << setw(8)  << "Edad"
            << setw(8)  << "Nota" << endl;
    archivo << string(66, '-') << endl;
}

void ingresarRegistros(ofstream &archivo) {
    int cantidad = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= cantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        string nombres  = leerTexto("Nombres: ");
        string aPaterno = leerTexto("A. Paterno: ");
        string aMaterno = leerTexto("A. Materno: ");
        int edad        = leerEntero("Edad: ", 1, 120);
        double nota     = leerNumero("Nota (0 a 20): ", 0, 20);

        // substr recorta textos largos para no desalinear las columnas
        archivo << left << setw(20) << nombres.substr(0, 19)
                << setw(15) << aPaterno.substr(0, 14)
                << setw(15) << aMaterno.substr(0, 14)
                << setw(8)  << edad
                << setw(8)  << nota << endl;
    }
    cout << "\nRegistros guardados en " << ARCHIVO << endl;
}

// Crea el archivo desde cero
void escribirArchivo() {
    if (tieneDatos()) {
        string r = leerLinea("Se borraran los registros anteriores. Continuar? (s/n): ");
        if (r != "s" && r != "S") {
            cout << "Operacion cancelada" << endl;
            return;
        }
    }

    ofstream archivo(ARCHIVO);
    if (!archivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    escribirCabecera(archivo);
    ingresarRegistros(archivo);
}

// Muestra el contenido del archivo
void leerArchivo() {
    ifstream archivo(ARCHIVO);
    if (!archivo || !tieneDatos()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }

    cout << "\n--- Contenido de " << ARCHIVO << " ---\n" << endl;
    string linea;
    while (getline(archivo, linea))
        cout << linea << endl;
}

// Agrega registros al final sin borrar los anteriores
void agregarRegistros() {
    bool existe = tieneDatos();

    ofstream archivo(ARCHIVO, ios::app);
    if (!archivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    if (!existe)
        escribirCabecera(archivo);
    ingresarRegistros(archivo);
}

int main() {
    int opcion;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Salir" << endl;
        opcion = leerEntero("Elige una opcion: ", 1, 4);

        switch (opcion) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: cout << "Hasta luego" << endl; break;
        }
    } while (opcion != 4);

    return 0;
}