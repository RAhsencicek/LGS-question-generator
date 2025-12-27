#!/usr/bin/env python3
"""
LGS Türkçe Soru Üretim Modeli - Veri Hazırlama Pipeline
========================================================

Bu script mevcut LGS soru veri setini model eğitimi için hazırlar:
- CSV/JSON verilerini yükler
- Train/Validation/Test split yapar (70/15/15)
- Stratified split ile yıllara göre dengeli dağılım sağlar
- Model eğitimi için uygun formata dönüştürür
"""

import json
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from typing import Dict, List, Tuple
import argparse


class LGSDataPreparation:
    """LGS soru veri seti hazırlama sınıfı"""
    
    def __init__(self, data_dir: str = "data/kaggle"):
        self.data_dir = Path(data_dir)
        self.df = None
        self.train_df = None
        self.val_df = None
        self.test_df = None
    
    def load_data(self, filename: str = "lgs_turkce_gecerli.csv") -> pd.DataFrame:
        """CSV dosyasından veriyi yükle"""
        filepath = self.data_dir / filename
        print(f"📁 Veri yükleniyor: {filepath}")
        
        self.df = pd.read_csv(filepath)
        print(f"✅ {len(self.df)} soru yüklendi")
        print(f"📊 Kolonlar: {list(self.df.columns)}")
        
        return self.df
    
    def analyze_data(self) -> Dict:
        """Veri seti istatistiklerini analiz et"""
        if self.df is None:
            raise ValueError("Önce load_data() çağrılmalı")
        
        stats = {
            "total_questions": len(self.df),
            "years": self.df["yil"].value_counts().to_dict(),
            "months": self.df["ay"].value_counts().to_dict() if "ay" in self.df.columns else {},
            "answer_distribution": self.df["dogru_cevap"].value_counts().to_dict(),
            "avg_question_length": self.df["soru_metni"].str.len().mean(),
            "avg_option_length": {
                "A": self.df["secenek_A"].str.len().mean(),
                "B": self.df["secenek_B"].str.len().mean(),
                "C": self.df["secenek_C"].str.len().mean(),
                "D": self.df["secenek_D"].str.len().mean(),
            }
        }
        
        print("\n📈 Veri Seti İstatistikleri:")
        print(f"   Toplam soru: {stats['total_questions']}")
        print(f"   Yıllara göre dağılım: {stats['years']}")
        print(f"   Ortalama soru uzunluğu: {stats['avg_question_length']:.0f} karakter")
        
        return stats
    
    def create_stratified_split(
        self, 
        train_ratio: float = 0.70,
        val_ratio: float = 0.15,
        test_ratio: float = 0.15,
        random_state: int = 42
    ) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
        """
        Yıllara göre stratified train/val/test split oluştur
        
        Args:
            train_ratio: Eğitim verisi oranı (varsayılan: 0.70)
            val_ratio: Validasyon verisi oranı (varsayılan: 0.15)
            test_ratio: Test verisi oranı (varsayılan: 0.15)
            random_state: Tekrarlanabilirlik için seed
        
        Returns:
            (train_df, val_df, test_df) tuple
        """
        if self.df is None:
            raise ValueError("Önce load_data() çağrılmalı")
        
        assert abs(train_ratio + val_ratio + test_ratio - 1.0) < 0.001, \
            "Oranların toplamı 1.0 olmalı"
        
        print(f"\n🔀 Stratified split oluşturuluyor...")
        print(f"   Train: {train_ratio*100:.0f}%, Val: {val_ratio*100:.0f}%, Test: {test_ratio*100:.0f}%")
        
        # İlk olarak train ve temp'e ayır
        temp_ratio = val_ratio + test_ratio
        self.train_df, temp_df = train_test_split(
            self.df,
            test_size=temp_ratio,
            stratify=self.df["yil"],
            random_state=random_state
        )
        
        # Sonra temp'i val ve test'e ayır
        val_test_ratio = test_ratio / temp_ratio
        self.val_df, self.test_df = train_test_split(
            temp_df,
            test_size=val_test_ratio,
            stratify=temp_df["yil"],
            random_state=random_state
        )
        
        print(f"✅ Split tamamlandı:")
        print(f"   Train: {len(self.train_df)} soru")
        print(f"   Validation: {len(self.val_df)} soru")
        print(f"   Test: {len(self.test_df)} soru")
        
        return self.train_df, self.val_df, self.test_df
    
    def format_for_generation(self, df: pd.DataFrame) -> List[Dict]:
        """
        Veriyi soru üretim modeli için formatlı bir yapıya dönüştür
        
        Format:
        {
            "input": "Bir LGS Türkçe sorusu üret.",
            "output": "Soru: ... A) ... B) ... C) ... D) ... Doğru Cevap: ..."
        }
        """
        formatted_data = []
        
        for _, row in df.iterrows():
            output_text = f"""Soru: {row['soru_metni']}

A) {row['secenek_A']}
B) {row['secenek_B']}
C) {row['secenek_C']}
D) {row['secenek_D']}

Doğru Cevap: {row['dogru_cevap']}"""
            
            formatted_data.append({
                "input": "Bir LGS Türkçe çoktan seçmeli sorusu üret.",
                "output": output_text,
                "metadata": {
                    "yil": row["yil"],
                    "ay": row.get("ay", ""),
                    "soru_id": row.get("soru_id", ""),
                    "kaynak": row.get("kaynak", "")
                }
            })
        
        return formatted_data
    
    def save_splits(self, output_dir: str = "data/processed"):
        """İşlenmiş verileri kaydet"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        print(f"\n💾 Veriler kaydediliyor: {output_path}")
        
        # CSV olarak kaydet
        self.train_df.to_csv(output_path / "train.csv", index=False)
        self.val_df.to_csv(output_path / "val.csv", index=False)
        self.test_df.to_csv(output_path / "test.csv", index=False)
        
        # JSON formatında kaydet (model eğitimi için)
        train_formatted = self.format_for_generation(self.train_df)
        val_formatted = self.format_for_generation(self.val_df)
        test_formatted = self.format_for_generation(self.test_df)
        
        with open(output_path / "train.json", "w", encoding="utf-8") as f:
            json.dump(train_formatted, f, ensure_ascii=False, indent=2)
        
        with open(output_path / "val.json", "w", encoding="utf-8") as f:
            json.dump(val_formatted, f, ensure_ascii=False, indent=2)
        
        with open(output_path / "test.json", "w", encoding="utf-8") as f:
            json.dump(test_formatted, f, ensure_ascii=False, indent=2)
        
        print(f"✅ Dosyalar kaydedildi:")
        print(f"   - train.csv / train.json ({len(self.train_df)} soru)")
        print(f"   - val.csv / val.json ({len(self.val_df)} soru)")
        print(f"   - test.csv / test.json ({len(self.test_df)} soru)")
        
        return output_path


def main():
    parser = argparse.ArgumentParser(description="LGS Veri Hazırlama Pipeline")
    parser.add_argument("--data-dir", default="data/kaggle", help="Kaynak veri dizini")
    parser.add_argument("--output-dir", default="data/processed", help="Çıktı dizini")
    parser.add_argument("--train-ratio", type=float, default=0.70, help="Train oranı")
    parser.add_argument("--val-ratio", type=float, default=0.15, help="Validation oranı")
    parser.add_argument("--test-ratio", type=float, default=0.15, help="Test oranı")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument("--test", action="store_true", help="Test modunda çalıştır")
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("🎯 LGS Soru Üretim Modeli - Veri Hazırlama Pipeline")
    print("=" * 60)
    
    # Pipeline'ı çalıştır
    prep = LGSDataPreparation(args.data_dir)
    prep.load_data()
    prep.analyze_data()
    prep.create_stratified_split(
        train_ratio=args.train_ratio,
        val_ratio=args.val_ratio,
        test_ratio=args.test_ratio,
        random_state=args.seed
    )
    prep.save_splits(args.output_dir)
    
    print("\n" + "=" * 60)
    print("✅ Veri hazırlama tamamlandı!")
    print("=" * 60)
    
    if args.test:
        # Test modunda basit doğrulama yap
        print("\n🧪 Test modu: Doğrulama yapılıyor...")
        assert len(prep.train_df) > len(prep.val_df), "Train, val'dan büyük olmalı"
        assert len(prep.train_df) > len(prep.test_df), "Train, test'ten büyük olmalı"
        print("✅ Tüm testler başarılı!")


if __name__ == "__main__":
    main()
