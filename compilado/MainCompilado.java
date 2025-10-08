package compilado;
import java.io.IOException;

import compilado.utils.LeerAleatorios;

public class MainCompilado {

    private static int [] datos10k;
    private static int [] datos100k;
    private static int [] datos1M;

    public static void cargarDatos() throws java.io.IOException {
        datos10k = LeerAleatorios.leerDatos10000();
        datos100k = LeerAleatorios.leerDatos100000();
        datos1M = LeerAleatorios.leerDatos1000000();
    }

    public static void main(String[] args) {

        try {
            cargarDatos();
        } catch (IOException e) {
            System.err.println("Error al leer los archivos de datos: " + e.getMessage());
            return;
        }
    }

}
