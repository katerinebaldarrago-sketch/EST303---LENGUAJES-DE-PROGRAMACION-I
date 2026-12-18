#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>
#include <cstdio>
#include <cctype>
#include <vector>

using namespace std;

const string ARCHIVO = "notas.txt";
const double NOTA_APROBATORIA = 10.5;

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

// Pide los datos de un alumno y devuelve la fila con formato
string pedirRegistro() {
    string nombres  = leerTexto("Nombres: ");
    string aPaterno = leerTexto("A. Paterno: ");
    string aMaterno = leerTexto("A. Materno: ");
    int edad        = leerEntero("Edad: ", 1, 120);
    double nota     = leerNumero("Nota (0 a 20): ", 0, 20);

    // substr recorta textos largos para no desalinear las columnas
    stringstream fila;
    fila << left << setw(20) << nombres.substr(0, 19)
         << setw(15) << aPaterno.substr(0, 14)
         << setw(15) << aMaterno.substr(0, 14)
         << setw(8)  << edad
         << setw(8)  << nota;
    return fila.str();
}

void ingresarRegistros(ofstream &archivo) {
    int cantidad = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= cantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        archivo << pedirRegistro() << endl;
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

// Carga solo los registros (salta las 2 lineas de cabecera)
vector<string> cargarRegistros() {
    vector<string> registros;
    ifstream archivo(ARCHIVO);
    string linea;
    int numero = 0;
    while (getline(archivo, linea))
        if (++numero > 2 && !linea.empty())
            registros.push_back(linea);
    return registros;
}

// Reescribe el archivo usando uno temporal, para no perder datos si falla
bool guardarRegistros(const vector<string> &registros) {
    const string TEMPORAL = "notas.tmp";
    ofstream archivo(TEMPORAL);
    if (!archivo)
        return false;
    escribirCabecera(archivo);
    for (size_t i = 0; i < registros.size(); i++)
        archivo << registros[i] << endl;
    archivo.close();
    if (!archivo)
        return false;
    remove(ARCHIVO.c_str());
    return rename(TEMPORAL.c_str(), ARCHIVO.c_str()) == 0;
}

// Muestra los registros numerados y devuelve la posicion elegida (-1 = cancelar)
int elegirRegistro(const vector<string> &registros) {
    if (registros.empty()) {
        cout << "Todavia no hay registros" << endl;
        return -1;
    }
    cout << endl;
    for (size_t i = 0; i < registros.size(); i++)
        cout << setw(4) << right << i + 1 << ". " << registros[i] << endl;
    return leerEntero("Numero de registro (0 para cancelar): ",
                      0, static_cast<int>(registros.size())) - 1;
}

void borrarRegistro() {
    vector<string> registros = cargarRegistros();
    int pos = elegirRegistro(registros);
    if (pos < 0)
        return;

    cout << registros[pos] << endl;
    string r = leerLinea("Borrar este registro? (s/n): ");
    if (r != "s" && r != "S") {
        cout << "Operacion cancelada" << endl;
        return;
    }
    registros.erase(registros.begin() + pos);
    cout << (guardarRegistros(registros) ? "Registro borrado"
                                         : "No se pudo guardar el archivo") << endl;
}

void modificarRegistro() {
    vector<string> registros = cargarRegistros();
    int pos = elegirRegistro(registros);
    if (pos < 0)
        return;

    cout << "\nIngresa los nuevos datos" << endl;
    registros[pos] = pedirRegistro();
    cout << (guardarRegistros(registros) ? "Registro modificado"
                                         : "No se pudo guardar el archivo") << endl;
}

string aMinusculas(string texto) {
    for (size_t i = 0; i < texto.size(); i++)
        texto[i] = tolower(static_cast<unsigned char>(texto[i]));
    return texto;
}

// Busca por nombre o apellido, sin distinguir mayusculas
void buscarRegistro() {
    vector<string> registros = cargarRegistros();
    if (registros.empty()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    string buscado = aMinusculas(leerTexto("Nombre o apellido a buscar: "));
    int encontrados = 0;
    for (size_t i = 0; i < registros.size(); i++) {
        // los primeros 50 caracteres son nombres y apellidos
        if (aMinusculas(registros[i].substr(0, 50)).find(buscado) != string::npos) {
            cout << registros[i] << endl;
            encontrados++;
        }
    }
    cout << "Coincidencias: " << encontrados << endl;
}

// Promedio, nota mayor, nota menor y aprobados
void mostrarEstadisticas() {
    vector<string> registros = cargarRegistros();
    double suma = 0, mayor = 0, menor = 20;
    int total = 0, aprobados = 0;

    for (size_t i = 0; i < registros.size(); i++) {
        if (registros[i].size() <= 58)
            continue;
        double nota = atof(registros[i].substr(58).c_str());
        suma += nota;
        if (nota > mayor) mayor = nota;
        if (nota < menor) menor = nota;
        if (nota >= NOTA_APROBATORIA) aprobados++;
        total++;
    }
    if (total == 0) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    cout << "\nAlumnos:      " << total
         << "\nPromedio:     " << suma / total
         << "\nNota mayor:   " << mayor
         << "\nNota menor:   " << menor
         << "\nAprobados:    " << aprobados
         << "\nDesaprobados: " << total - aprobados << endl;
}

int main() {
    int opcion;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Borrar registro" << endl;
        cout << "5. Modificar registro" << endl;
        cout << "6. Buscar registro" << endl;
        cout << "7. Estadisticas" << endl;
        cout << "8. Salir" << endl;
        opcion = leerEntero("Elige una opcion: ", 1, 8);

        switch (opcion) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: borrarRegistro();      break;
            case 5: modificarRegistro();   break;
            case 6: buscarRegistro();      break;
            case 7: mostrarEstadisticas(); break;
            case 8: cout << "Hasta luego" << endl; break;
        }
    } while (opcion != 8);

    return 0;
}