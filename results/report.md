# Verified synthetic starter benchmark

Five ordered synthetic spot-burden classes with radial masking, training-only centroids and quadratic weighted kappa. No real fundus images or retinopathy severity claims.

Original synthetic fixtures only; no clinical performance.

```json
{
  "model": {
    "mean": [
      0.13867791842475385,
      0.6179782686633022
    ],
    "sd": [
      0.08413011406262348,
      0.03989419287767994
    ],
    "centers": [
      [
        -1.4059663202602495,
        1.399651142021571
      ],
      [
        -0.6912807056214187,
        0.6918897396890311
      ],
      [
        0.010866564900941381,
        -0.060424304515200276
      ],
      [
        0.7046549393456544,
        -0.6600358104811569
      ],
      [
        1.3817255216350732,
        -1.371080766714247
      ]
    ],
    "fit_split": "train"
  },
  "validation": {
    "confusion_rows_true": [
      [
        3,
        0,
        0,
        0,
        0
      ],
      [
        0,
        3,
        0,
        0,
        0
      ],
      [
        0,
        1,
        2,
        0,
        0
      ],
      [
        0,
        0,
        1,
        1,
        1
      ],
      [
        0,
        0,
        0,
        0,
        3
      ]
    ],
    "accuracy": 0.8,
    "macro_f1_defined_classes": 0.7761904761904762,
    "per_class_f1": [
      1.0,
      0.8571428571428571,
      0.6666666666666666,
      0.5,
      0.8571428571428571
    ],
    "cohens_kappa": 0.7500000000000001,
    "support": 15,
    "quadratic_weighted_kappa": 0.9523809523809523,
    "predictions": [
      0,
      1,
      2,
      2,
      4,
      0,
      1,
      2,
      3,
      4,
      0,
      1,
      1,
      4,
      4
    ]
  },
  "test": {
    "confusion_rows_true": [
      [
        3,
        0,
        0,
        0,
        0
      ],
      [
        0,
        3,
        0,
        0,
        0
      ],
      [
        0,
        0,
        3,
        0,
        0
      ],
      [
        0,
        0,
        1,
        1,
        1
      ],
      [
        0,
        0,
        0,
        1,
        2
      ]
    ],
    "accuracy": 0.8,
    "macro_f1_defined_classes": 0.7847619047619048,
    "per_class_f1": [
      1.0,
      1.0,
      0.8571428571428571,
      0.4,
      0.6666666666666666
    ],
    "cohens_kappa": 0.7500000000000001,
    "support": 15,
    "quadratic_weighted_kappa": 0.9491525423728814,
    "predictions": [
      0,
      1,
      2,
      3,
      3,
      0,
      1,
      2,
      2,
      4,
      0,
      1,
      2,
      4,
      4
    ]
  }
}
```

Split audit: {"records": 75, "groups": 15, "split_records": {"train": 45, "validation": 15, "test": 15}, "duplicate_payloads": 0, "group_overlap": 0}
Data SHA256: 1b47d1f5fcc0224e868db95e00aa78d266278c88bdb03a3c27e8ce487b3dbf89
