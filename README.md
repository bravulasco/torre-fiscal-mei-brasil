# Monitor Fiscal MEI 2026 & Fator R Simples Nacional (Brasil)

SDK e CLI Python leve (zero dependências externas) para monitorar o teto anual MEI (R$ 81.000) e calcular automaticamente o Fator R (>= 28%) para tributação reduzida no Anexo III.

## Como usar
```python
from fiscal_mei import analyze_fiscal_health
print(analyze_fiscal_health(64800, 19000))
```

## Testes
```bash
python -m unittest discover -s tests -v
```

## Versão Web / API REST & Consultoria
Solicite integração ou automação sob medida em hermesamoraa@gmail.com
