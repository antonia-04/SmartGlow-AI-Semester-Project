# 🧠 SMARTGLOW

[Teaser](https://drive.google.com/file/d/1VvYOvpaY8Ys7fs35l5NFMYl4K8iW4KVO/view?usp=sharing): 

## 👥 Echipă

* Mera Maria-Mădălina
* Moga Antonia-Teodora
* Moisă Clementina
* Muntean Larisa

## 📄 Documentație

* [Docs Google](https://docs.google.com/document/d/18mDviQmpkgwl8IZX0pVNrYCMJiS0_PtLkZ4bX_4DqbM/edit?usp=sharing)
* [Dataset principal](https://drive.google.com/drive/folders/178J4cy6DblcgNz1ka8KQjRMcnDzC-dt0?usp=sharing)
* [Analiza date](https://github.com/LauraDiosan-CS/ai-projects-smartglow/blob/main/Complete_Dataset_Analysis.ipynb)

## 📦 Structura Dataset-ului

```
acne/
   ├── acne_level1
   ├── acne_level2
   └── acne_level3
darkspots/
blackheads/
wrinkles/
clear_skin/
```


## 🎯 Scop

Dezvoltarea unui sistem inteligent care să permită:

* Identificarea automată a problemelor cosmetice ale tenului (riduri, puncte negre, acnee etc.)
* Oferirea de recomandări personalizate pentru îngrijirea pielii


## 💡 Ideea de bază

**Riduri:**
Ridurile faciale sunt indicatori importanți pentru estimarea vârstei și recunoașterea expresiilor. Segmentarea ridurilor este esențială în prevenirea îmbătrânirii faciale și este un domeniu activ în cercetare și cosmetică.

**Acnee:**
Acneea este o boală a pielii cauzată de bacterii, exces de sebum și celule moarte. Afectează în special adolescenții, dar poate apărea la orice vârstă. Detectarea automată este dificilă din cauza asemănărilor cu alte afecțiuni cutanate.

Prin utilizarea unei imagini faciale, se pot identifica automat aceste probleme și genera recomandări. Algoritmii AI ajută la segmentarea și cuantificarea afecțiunilor cutanate.



## ✅ Rezultate obținute

| Problemă                                 | Acuratețe obținută |
| ---------------------------------------- | ------------------ |
| Detectarea acneei                        | 90.65%             |
| Clasificarea severității acneei          | 62.62%             |
| Detectarea hiperpigmentării (dark spots) | 54%                |
| Detectarea ridurilor                     | 79.25%             |
| Detectarea punctelor negre               | 94%                |



## 🧪 TODO List

### 1. Definirea problemei

* Ce se dă și ce se cere?
* De ce este nevoie de AI pentru a rezolva problema?

### 2. Analiza datelor de intrare

* Ce tipuri de date avem?
* Câte date sunt disponibile?
* Ce distribuție au datele?

### 3. Dezvoltarea unei mini-aplicații software

* Să primească datele de intrare (imagine facială)
* Să genereze un rezultat hard-coded (test inițial)
* Să fie pregătită pentru integrarea AI-ului

### 4. Dezvoltarea modelului AI și evaluarea performanței

* Arhitectura modelului utilizat
* Parametrii și hiper-parametrii de antrenare
* Metrici de performanță monitorizați

### 5. Propuneri de îmbunătățiri

* Creșterea calității datasetului
* Segmentare mai fină
* Rețele de tip ensemble sau attention-based

---

## 📚 Date suplimentare & surse

### Dataset-uri externe

* **SkinMate** – [GitHub](https://github.com/C23-PR556-SkinMate/skinmate-machine-learning)
* **HAM10000 Dataset** – [Scientific Data](https://www.fc.up.pt/addi/ph2%20database.html)
* [Alte imagini dermatologice](https://drive.google.com/drive/folders/10LA7gA1aUot8V-JTfv9zYlpKCbLj4UXg)

---

## 📖 Bibliografie

* Aboulmira et al. (2024) – *SkinHealthMate app: An AI-powered digital platform for skin disease diagnosis*
  [Link articol](https://www.sciencedirect.com/science/article/pii/S2772941924000954#bib0026)

* Kim et al. (2023) – *Facial wrinkle segmentation using weighted deep supervision and semi-automatic labeling*
  [Link articol](https://www.sciencedirect.com/science/article/pii/S0933365723001938)

* Liu et al. (2024) – *Detection of facial wrinkles: Database, detection algorithm, and metrics*
  [Link articol](https://www.sciencedirect.com/science/article/pii/S0010482524005158?ref=pdf_download&fr=RR-2&rr=90f4ac833a5dc9e5#sec1)

* Kim et al. (2024) – *Semi-Supervised Facial Acne Segmentation Using Bidirectional Copy–Paste*
  [Link articol](https://www.mdpi.com/2075-4418/14/10/1040#B30-diagnostics-14-01040)

* Kim et al. (2023) – *Facial acne segmentation based on deep learning with center point loss*
  [Link articol](https://ieeexplore.ieee.org/abstract/document/10178708)

