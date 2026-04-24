#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script simple para ejecutar la comparación de cajas
Uso: python ejecutar_comparacion.py
"""

from comparador_cajas import ComparadorCajas

def main():
    try:
        comparador = ComparadorCajas()
        exito = comparador.ejecutar_comparacion()
        
        if exito:
            print("\n✅ Proceso completado exitosamente")
            input("\nPresiona Enter para salir...")
        else:
            print("\n❌ Error durante el proceso")
            input("\nPresiona Enter para salir...")
            
    except KeyboardInterrupt:
        print("\n\nProceso cancelado por el usuario")
    except Exception as e:
        print(f"\n❌ Error inesperado: {str(e)}")
        input("\nPresiona Enter para salir...")

if __name__ == "__main__":
    main()