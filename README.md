# Comparador de Cajas

Esta aplicación compara dos archivos Excel para identificar códigos de cajas faltantes.

## Archivos requeridos

- `Media/Boxes.xlsx` - Archivo con columna "CODIGO CAJA"
- `Media/Cajas.xlsx` - Archivo con columnas "Codigo" y "Existe"

## Funcionamiento

1. Lee la columna "CODIGO CAJA" del archivo Boxes.xlsx
2. Compara con la columna "Codigo" del archivo Cajas.xlsx
3. Marca con "X" en la columna "Existe" los códigos que NO están en Boxes.xlsx
4. Crea un backup automático antes de modificar

## Uso

### Opción 1: Script directo
```bash
python comparador_cajas.py
```

### Opción 2: Script con interfaz
```bash
python ejecutar_comparacion.py
```

## Resultado

- Los códigos que existen en ambos archivos se dejan sin marcar
- Los códigos que solo están en Cajas.xlsx se marcan con "X" en la columna "Existe"
- Se crea un backup automático del archivo original

## Estructura del proyecto (limpia)