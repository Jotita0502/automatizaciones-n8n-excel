import pandas as pd
import argparse

def transform(input_path, output_path):
    df = pd.read_excel(input_path)
    df['monto'] = pd.to_numeric(df.get('monto', 0), errors='coerce').fillna(0)
    df['cuenta'] = df.get('cuenta','').astype(str).str.zfill(12)
    df = df[df['ruc'].notna()]
    df.to_excel(output_path, index=False)
    print(f"Archivo generado: {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    transform(args.input, args.output)
