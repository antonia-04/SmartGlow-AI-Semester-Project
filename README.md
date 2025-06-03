## Monitorizare probleme cosmetice ale tenului (riduri, puncte negre, acnee, etc.)

Echipă:

Mera Maria-Mădălina

Moga Antonia-Teodora

Moisă Clementina

Muntean Larisa

DOCS: [link](https://docs.google.com/document/d/18mDviQmpkgwl8IZX0pVNrYCMJiS0_PtLkZ4bX_4DqbM/edit?usp=sharing)

Dataset: [Dataset](https://drive.google.com/drive/folders/178J4cy6DblcgNz1ka8KQjRMcnDzC-dt0?usp=sharing)

### INFO pentru a rula ce am facut:

descarca fisierele din acnee si clear_skin si modifica path urile!

cd "Python Project" 

python -m venv smartglow-env
& ".\smartglow-env\Scripts\Activate.ps1"
pip install fastapi uvicorn tensorflow pillow numpy
pip install scikit-learn


python acne_train.py => se creeaza modelul in acne_model.h5 (local)

python acne_test_antonia.py

pip install python-multipart

pip install pillow

pip install fastapi[all]

python api.py

uvicorn main:app --reload


## Rezultate obținute:

Final validation accuracy: 62.62%

Binary accuracy (acne vs clear_skin):
Binary acne detection accuracy: 90.65%


#### Scop

Dezvoltarea unui sistem inteligent care sa permita identificarea problemelor cosmetice ale tenului (riduri, puncte negre, acnee, etc.) si sa ofere recomandari pentru ingrijirea pielii.


#### Ideea de baza

Ridurile faciale sunt indicatori majori pentru estimarea vârstei umane și identificarea emoțiilor umane. Numeroși cercetători au propus metode de segmentare a ridurilor faciale, iar companiile de cosmetice continuă să lanseze diverse tipuri de tratamente pentru riduri. Segmentarea ridurilor faciale este un domeniu important de cercetare pentru prevenirea îmbătrânirii faciale. 

Acneea este o boală a pielii cauzată în principal de bacterii, foliculii de păr expuși la grasimi și celulele moarte ale pielii. Acestea declanșează uneori puncte albe, puncte negre sau coșuri, de obicei pe fata, gât, brațe și spatele umerilor. Acneea la adolescenți este cea mai severă, deși afectează persoane de orice vârstă. Medicii pot detecta cu ușurință acneea prin examinarea pielii pacientului, dar detectarea automată a acneei nu este ușoară pentru că aceasta poate fi confundată cu alte tipuri de leziuni ale pielii.

Pornind de la o poza a fetei pe care o clienta/un client si-o realizeaza, sa se identifice problemele cosmetice ale tenului si sa se ofere recomandari pentru ingrijirea pielii. Algoritmii de AI pot fi folosiți pentru a segmenta ridurile/acneea/punctele negre faciale din imagini, pentru a le cuantifica și pentru a oferi recomandări pentru îngrijirea pielii. 

#### TODOlist

1. Definirea problemei 
    - ce se da si ce se cere?
    - de ce e nevoie de AI pentru a rezolva problema?
2. Analiza datelor de intrare
    - ce tip de date avem?
    - cate date avem?
    - ce distributie au datele?
3. Dezvoltarea unei mini-aplicatii software care
    - sa primeasca datele de intrare (in formatul corespunzator)
    - sa ofere rezultatul (in formatul corespunzator) - hard-coded
    - sa fie pregatita pentru a integra modelul de AI
3. Dezvoltarea unui model de AI si evaluarea performantei
    - ce arhitectura are modelul de AI?
    - ce setup (parametrii si hiper-parametrii) se folosesc pentru antrenarea si validarea modelului de AI?
    - ce metrici de performanta se monitorizeaza?
4. Propuneri de imbunatatiri


#### Data
- SkinMate [link](https://github.com/C23-PR556-SkinMate/skinmate-machine-learning)
- set de date [link](https://drive.google.com/drive/folders/10LA7gA1aUot8V-JTfv9zYlpKCbLj4UXg)
- Tschandl, P., Rosendahl, C., & Kittler, H. (2018). The HAM10000 dataset, a large collection of multi-source dermatoscopic images of common pigmented skin lesions. Scientific data, 5(1), 1-9. [link](https://www.fc.up.pt/addi/ph2%20database.html) 

#### Bibliografie

- Aboulmira, A., Lachgar, M., Hrimech, H., Camara, A., Elbahja, C., Elmansouri, A., & Hassini, Y. (2024). SkinHealthMate app: An AI-powered digital platform for skin disease diagnosis. Systems and Soft Computing, 6, 200166. [link](https://www.sciencedirect.com/science/article/pii/S2772941924000954#bib0026)

- Kim, S., Yoon, H., Lee, J., & Yoo, S. (2023). Facial wrinkle segmentation using weighted deep supervision and semi-automatic labeling. Artificial Intelligence in Medicine, 145, 102679. [link](https://www.sciencedirect.com/science/article/pii/S0933365723001938)

- Liu, Z., Qi, Q., Wang, S., & Zhai, G. (2024). A novel approach to the detection of facial wrinkles: Database, detection algorithm, and evaluation metrics. Computers in Biology and Medicine, 174, 108431. [link](https://www.sciencedirect.com/science/article/pii/S0010482524005158?ref=pdf_download&fr=RR-2&rr=90f4ac833a5dc9e5#sec1)

- Kim, S., Yoon, H., & Lee, J. (2024). Semi-Supervised Facial Acne Segmentation Using Bidirectional Copy–Paste. Diagnostics, 14(10), 1040. [link](https://www.mdpi.com/2075-4418/14/10/1040#B30-diagnostics-14-01040)

- Kim, S., Lee, C., Jung, G., Yoon, H., Lee, J., & Yoo, S. (2023, June). Facial acne segmentation based on deep learning with center point loss. In 2023 IEEE 36th International Symposium on Computer-Based Medical Systems (CBMS) (pp. 678-683). IEEE. [link](https://ieeexplore.ieee.org/abstract/document/10178708)
