import pandas as pd
import os
from datetime import datetime

class ComparadorCajas:
    def __init__(self):
        self.boxes_path = os.path.join("Media", "Boxes.xlsx")
        self.cajas_path = os.path.join("Media", "Cajas.xlsx")
        
    def cargar_archivos(self):
        """Carga ambos archivos Excel"""
        try:
            print("Cargando archivos Excel...")
            
            # Cargar Boxes.xlsx
            self.df_boxes = pd.read_excel(self.boxes_path)
            print(f"Boxes.xlsx cargado: {len(self.df_boxes)} filas")
            print(f"Columnas en Boxes: {list(self.df_boxes.columns)}")
            
            # Cargar Cajas.xlsx
            self.df_cajas = pd.read_excel(self.cajas_path)
            print(f"Cajas.xlsx cargado: {len(self.df_cajas)} filas")
            print(f"Columnas en Cajas: {list(self.df_cajas.columns)}")
            
            return True
            
        except Exception as e:
            print(f"Error al cargar archivos: {str(e)}")
            return False
    
    def comparar_codigos(self):
        """Compara los códigos y marca los faltantes"""
        try:
            print("\nIniciando comparación...")
            
            # Obtener códigos de Boxes (columna CODIGO CAJA)
            if 'CODIGO CAJA' not in self.df_boxes.columns:
                print("Error: No se encontró la columna 'CODIGO CAJA' en Boxes.xlsx")
                return False
                
            codigos_boxes = set(self.df_boxes['CODIGO CAJA'].astype(str).str.strip().str.upper())
            print(f"Códigos únicos en Boxes: {len(codigos_boxes)}")
            
            # Obtener códigos de Cajas (columna Codigo)
            if 'Codigo' not in self.df_cajas.columns:
                print("Error: No se encontró la columna 'Codigo' en Cajas.xlsx")
                return False
            
            # Asegurar que existe la columna 'Existe'
            if 'Existe' not in self.df_cajas.columns:
                self.df_cajas['Existe'] = ''
                print("Columna 'Existe' creada en Cajas.xlsx")
            
            # Limpiar códigos de Cajas
            self.df_cajas['Codigo_limpio'] = self.df_cajas['Codigo'].astype(str).str.strip().str.upper()
            
            # Marcar códigos faltantes
            codigos_encontrados = 0
            codigos_faltantes = 0
            
            for index, row in self.df_cajas.iterrows():
                codigo_caja = row['Codigo_limpio']
                
                if codigo_caja in codigos_boxes:
                    # Código existe en Boxes, dejar como está
                    codigos_encontrados += 1
                else:
                    # Código no existe en Boxes, marcar con X
                    self.df_cajas.at[index, 'Existe'] = 'X'
                    codigos_faltantes += 1
            
            # Eliminar columna temporal
            self.df_cajas.drop('Codigo_limpio', axis=1, inplace=True)
            
            print(f"\nResultados:")
            print(f"Códigos encontrados: {codigos_encontrados}")
            print(f"Códigos faltantes (marcados con X): {codigos_faltantes}")
            
            return True
            
        except Exception as e:
            print(f"Error durante la comparación: {str(e)}")
            return False
    
    def guardar_resultado(self):
        """Guarda el archivo Cajas.xlsx actualizado"""
        try:
            # Crear backup del archivo original
            backup_path = self.cajas_path.replace('.xlsx', f'_backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx')
            self.df_cajas_original = pd.read_excel(self.cajas_path)
            self.df_cajas_original.to_excel(backup_path, index=False)
            print(f"Backup creado: {backup_path}")
            
            # Guardar archivo actualizado
            self.df_cajas.to_excel(self.cajas_path, index=False)
            print(f"Archivo actualizado guardado: {self.cajas_path}")
            
            return True
            
        except Exception as e:
            print(f"Error al guardar: {str(e)}")
            return False
    
    def ejecutar_comparacion(self):
        """Ejecuta todo el proceso de comparación"""
        print("=== COMPARADOR DE CAJAS ===")
        print(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("\nEste script comparará:")
        print("- Columna 'CODIGO CAJA' de Boxes.xlsx")
        print("- Columna 'Codigo' de Cajas.xlsx")
        print("- Marcará con 'X' en 'Existe' los códigos faltantes\n")
        
        if not self.cargar_archivos():
            return False
            
        if not self.comparar_codigos():
            return False
            
        if not self.guardar_resultado():
            return False
            
        print("\n¡Comparación completada exitosamente!")
        print("Los códigos que no están en Boxes.xlsx han sido marcados con 'X' en la columna 'Existe'")
        return True

if __name__ == "__main__":
    comparador = ComparadorCajas()
    comparador.ejecutar_comparacion()