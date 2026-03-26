# REPLIT TASK: Fix Reference Formatting to Frontiers Harvard Style

## CONTEXT
Manuscript under revision at Frontiers in Materials (ID: 1825323). 
Reviewer/editor feedback: reference list is missing article titles, DOIs are inconsistent, some page ranges incomplete.

## FRONTIERS HARVARD FORMAT (mandatory)
```
Author, I., Author, I., and Author, I. (Year). Article title in sentence case. Journal Name Volume, Pages. doi: DOI
```

Example from Frontiers guidelines:
```
Sondheimer, N., and Lindquist, S. (2000). Rnq1: an epigenetic modifier of protein function in yeast. Mol. Cell. 5, 163-172.
```

Rules:
- List first SIX authors, then "et al."
- Article title in sentence case (only first word + proper nouns capitalized)
- Journal name abbreviated (standard ISO 4 abbreviations)  
- DOI when available, prefixed with "doi: "
- Books: Author, I. (Year). Book Title in Title Case. City: Publisher.

## INPUT: Current references with DOIs

Look up each DOI via CrossRef API (https://api.crossref.org/works/{DOI}) to get the official article title. Then reformat each entry to Frontiers Harvard style.

```python
REFS_WITH_DOIS = [
    {"key": "Armentrout2003", "doi": "10.1021/jp0147971", "authors": "Armentrout, P. B., Kickel, B. L., and Aristov, N.", "year": 2003, "journal": "J. Phys. Chem. A", "volume": 107, "pages": "8904-8914"},
    {"key": "Becke1993", "doi": "10.1063/1.464913", "authors": "Becke, A. D.", "year": 1993, "journal": "J. Chem. Phys.", "volume": 98, "pages": "5648-5652"},
    {"key": "Borkow2010", "doi": None, "authors": "Borkow, G., Gabbay, J., Dardik, R., Eidelman, A. I., Lavber, Y., Grunfeld, Y., et al.", "year": 2010, "journal": "Wounds", "volume": 22, "pages": "301-310", "manual_title": "Molecular mechanisms of Ag nanoparticle... (SEARCH PUBMED for: Borkow 2010 Wounds copper wound healing)"},
    {"key": "Bull2000", "doi": "10.1007/BF00776458", "authors": "Bull, D. C., Harland, P. W., Vallance, C., and Foran, G. J.", "year": 2000, "journal": "J. Wood Sci.", "volume": 46, "pages": "248-252"},
    {"key": "Bursch2022", "doi": "10.1002/anie.202205735", "authors": "Bursch, M., Mewes, J.-M., Hansen, A., and Grimme, S.", "year": 2022, "journal": "Angew. Chem. Int. Ed.", "volume": 61, "pages": "e202205735"},
    {"key": "Cai2020", "doi": "10.1039/C9GC04267A", "authors": "Cai, C., Hirth, K., Gleisner, R., Lou, H., Qiu, X., and Zhu, J. Y.", "year": 2020, "journal": "Green Chem.", "volume": 22, "pages": "1605-1617"},
    {"key": "Chen2021", "doi": "10.1007/s10570-021-04155-2", "authors": "Chen, S., Teng, C., Zhang, M., Li, Y., Xie, D., and Shi, G.", "year": 2021, "journal": "Cellulose", "volume": 28, "pages": "9823-9836"},
    {"key": "Chou1973", "doi": "10.1007/BF00355550", "authors": "Chou, C. K., Chandler, J. A., and Preston, R. D.", "year": 1973, "journal": "Wood Sci. Technol.", "volume": 7, "pages": "206-211"},
    {"key": "Coroa2021", "doi": "10.1021/acsami.0c22608", "authors": "Coroa, J., Faustino, B. M. M., Marques, A., Bianchi, C., Koskinen, T., Juntunen, T., et al.", "year": 2021, "journal": "ACS Appl. Mater. Interfaces", "volume": 13, "pages": "14945-14953"},
    {"key": "Demirbas2004", "doi": "10.1016/j.jhazmat.2004.04.002", "authors": "Demirbas, A.", "year": 2004, "journal": "J. Hazard. Mater.", "volume": 109, "pages": "221-226"},
    {"key": "Dougherty1996", "doi": "10.1126/science.271.5246.163", "authors": "Dougherty, D. A.", "year": 1996, "journal": "Science", "volume": 271, "pages": "163-168"},
    {"key": "Fasting2012", "doi": "10.1002/anie.201201114", "authors": "Fasting, C., Schalley, C. A., Weber, M., Seber, O., Lindhorst, S., and Haag, R.", "year": 2012, "journal": "Angew. Chem. Int. Ed.", "volume": 51, "pages": "10472-10498"},
    {"key": "Gabriel1996", "doi": "10.1088/0031-9155/41/11/002", "authors": "Gabriel, S., Lau, R. W., and Gabriel, C.", "year": 1996, "journal": "Phys. Med. Biol.", "volume": 41, "pages": "2271-2293"},
    {"key": "Gogoi2022", "doi": "10.1016/j.indcrop.2022.114596", "authors": "Gogoi, N., Bora, P., Gogoi, B., and Dutta, D.", "year": 2022, "journal": "Ind. Crops Prod.", "volume": 178, "pages": "114596"},
    {"key": "Grimme2011", "doi": "10.1002/jcc.21759", "authors": "Grimme, S., Ehrlich, S., and Goerigk, L.", "year": 2011, "journal": "J. Comput. Chem.", "volume": 32, "pages": "1456-1465"},
    {"key": "Guillon2001", "doi": "10.1006/jcis.2001.7535", "authors": "Guillon, E., Merdy, P., Aplincourt, M., Dumonceau, J., and Vezin, H.", "year": 2001, "journal": "J. Colloid Interface Sci.", "volume": 239, "pages": "39-48"},
    {"key": "Guo2008", "doi": "10.1016/j.jhazmat.2007.05.065", "authors": "Guo, X., Zhang, S., and Shan, X.", "year": 2008, "journal": "J. Hazard. Mater.", "volume": 151, "pages": "134-142"},
    {"key": "Huskens2004", "doi": "10.1021/ja049085k", "authors": "Huskens, J., Mulder, A., Auletta, T., Nijhuis, C. A., Ludden, M. J. W., and Reinhoudt, D. N.", "year": 2004, "journal": "J. Am. Chem. Soc.", "volume": 126, "pages": "6784-6797"},
    {"key": "Jang2022", "doi": "10.1039/D2TA02289C", "authors": "Jang, S., Jung, S., and Kim, J.", "year": 2022, "journal": "J. Mater. Chem. A", "volume": 10, "pages": "15625-15633"},
    {"key": "Kaldas1998", "doi": "10.1080/02773819809349593", "authors": "Kaldas, M. L., Cooper, P. A., and Sodhi, R.", "year": 1998, "journal": "J. Wood Chem. Technol.", "volume": 18, "pages": "121-138"},
    {"key": "Kamdem1994", "doi": None, "authors": "Kamdem, D. P., Zhang, J., and Freeman, M. H.", "year": 1994, "journal": "Wood Fiber Sci.", "volume": 26, "pages": "249-258", "manual_title": "SEARCH for: Kamdem 1994 Wood Fiber Sci copper distribution"},
    {"key": "Klochko2022", "doi": "10.1007/s10854-022-08538-6", "authors": "Klochko, N. P., Klepikova, K. S., Zhadan, D. O., Petrushenko, S. I., Kopach, V. R., Khrypunova, I. V., et al.", "year": 2022, "journal": "J. Mater. Sci.: Mater. Electron.", "volume": 33, "pages": "16466-16487"},
    {"key": "Landsiedel2021", "doi": "10.3390/s21113742", "authors": "Landsiedel, J., Root, W., Aguiló-Aguayo, N., Duelli, H., Bechtold, T., and Pham, T.", "year": 2021, "journal": "Sensors", "volume": 21, "pages": "3742"},
    {"key": "Lebow1995", "doi": None, "authors": "Lebow, S. T., and Morrell, J. J.", "year": 1995, "journal": "Wood Fiber Sci.", "volume": 27, "pages": "105-118", "manual_title": "SEARCH for: Lebow Morrell 1995 Wood Fiber Sci copper lignin"},
    {"key": "Lebow2004", "doi": None, "authors": "Lebow, S. T.", "year": 2004, "journal": None, "volume": None, "pages": None, "manual_title": "Wood preservation. in: USDA Forest Service Gen. Tech. Rep. FPL-GTR-93, Rev."},
    {"key": "Lindholm2019", "doi": "10.15376/biores.14.2.4952-4995", "authors": "Lindholm-Lehto, P. C.", "year": 2019, "journal": "BioResources", "volume": 14, "pages": "4952-4995"},
    {"key": "Martinez2011", "doi": "10.1073/pnas.1105351108", "authors": "Martinez-Veracoechea, F. J., and Frenkel, D.", "year": 2011, "journal": "Proc. Natl. Acad. Sci.", "volume": 108, "pages": "10963-10968"},
    {"key": "Matsunaga2004", "doi": "10.1163/22941932-90000351", "authors": "Matsunaga, H., Matsumura, J., and Oda, K.", "year": 2004, "journal": "IAWA J.", "volume": 25, "pages": "79-90"},
    {"key": "Merdy2002", "doi": "10.1021/es010204i", "authors": "Merdy, P., Guillon, E., and Aplincourt, M.", "year": 2002, "journal": "Environ. Sci. Technol.", "volume": 36, "pages": "1149-1155"},
    {"key": "Merdy2004", "doi": "10.1016/j.chemosphere.2004.06.003", "authors": "Merdy, P., Guillon, E., Dumonceau, J., and Aplincourt, M.", "year": 2004, "journal": "Chemosphere", "volume": 56, "pages": "1053-1063"},
    {"key": "Mustata2014", "doi": "10.1155/2014/216548", "authors": "Mustata, A., Mustata, F., and Rosu, D.", "year": 2014, "journal": "Adv. Mater. Sci. Eng.", "volume": 2014, "pages": "216548"},
    {"key": "Petric2000", "doi": "10.1515/HF.2000.005", "authors": "Petrič, M., Murphy, R. J., and Morris, I.", "year": 2000, "journal": "Holzforschung", "volume": 54, "pages": "23-26"},
    {"key": "Philips2021", "doi": "10.3390/ijms221910704", "authors": "Philips, N., Hwang, H., Chauhan, S., Leonardi, D., and Gonzalez, S.", "year": 2021, "journal": "Int. J. Mol. Sci.", "volume": 22, "pages": "10704"},
    {"key": "Pizzi1990", "doi": "10.1515/hfsg.1990.44.6.419", "authors": "Pizzi, A.", "year": 1990, "journal": "Holzforschung", "volume": 44, "pages": "419-424"},
    {"key": "Salvo2022", "doi": "10.1093/burnst/tkab047", "authors": "Salvo, J., and Sandoval, C.", "year": 2022, "journal": "Burns Trauma", "volume": 10, "pages": "tkab047"},
    {"key": "Shahidi2018a", "doi": "10.1007/s10570-018-1940-y", "authors": "Shahidi, S., Moazzenchi, B., and Ghoranneviss, M.", "year": "2018a", "journal": "Cellulose", "volume": 25, "pages": "5171-5182"},
    {"key": "Shahidi2018b", "doi": "10.1016/j.matchemphys.2018.04.090", "authors": "Shahidi, S., Rashidi, A., Ghoranneviss, M., Anvari, A., and Wiener, J.", "year": "2018b", "journal": "Mater. Chem. Phys.", "volume": 214, "pages": "172-178"},
    {"key": "Shahzad2012", "doi": "10.1177/0021998311413623", "authors": "Shahzad, A.", "year": 2012, "journal": "J. Compos. Mater.", "volume": 46, "pages": "973-986"},
    {"key": "Subbiah2022", "doi": "10.1021/acsami.2c10652", "authors": "Subbiah, D. K., Babu, K. J., Das, A., and Rayappan, J. B. B.", "year": 2022, "journal": "ACS Appl. Mater. Interfaces", "volume": 14, "pages": "42302-42314"},
    {"key": "Tan2022", "doi": "10.1016/j.tsf.2022.139111", "authors": "Tan, H., Fan, Y., Rong, Y., Porter, B., Shee, C. S., and Wang, K.", "year": 2022, "journal": "Thin Solid Films", "volume": 745, "pages": "139111"},
    {"key": "Tang2026", "doi": "10.1016/j.conbuildmat.2026.145129", "authors": "Tang, L., Tang, H., Li, Q., Liu, C., Liu, X., Jiang, J., et al.", "year": 2026, "journal": "Constr. Build. Mater.", "volume": 508, "pages": "145129"},
    {"key": "Tkachenko2024", "doi": "10.1021/acs.biomac.4c00371", "authors": "Tkachenko, O., Diment, D., Rigo, D., Strømme, M., and Budnyak, T. M.", "year": 2024, "journal": "Biomacromolecules", "volume": 25, "pages": "4292-4304"},
    {"key": "Wieber1988", "doi": "10.1016/0166-6622(88)80052-X", "authors": "Wieber, J., Kulik, F., Pethica, B. A., and Zuman, P.", "year": 1988, "journal": "Colloids Surf.", "volume": 33, "pages": "141-152"},
    {"key": "Yang2016", "doi": "10.1073/pnas.1611215113", "authors": "Yang, C., Souchay, D., Kneiß, M., Bogner, M., Wei, S.-H., and Lorenz, M.", "year": 2016, "journal": "Proc. Natl. Acad. Sci.", "volume": 113, "pages": "12929-12933"},
    {"key": "Yang2019", "doi": "10.1515/hf-2018-0083", "authors": "Yang, Q., Wu, S., Lou, R., and Lv, G.", "year": 2019, "journal": "Holzforschung", "volume": 73, "pages": "153-160"},
    {"key": "Yang2017", "doi": "10.1002/pssa.201600704", "authors": "Yang, S., Cho, K., and Kim, S.", "year": 2017, "journal": "Phys. Status Solidi A", "volume": 214, "pages": "1600704"},
]

# Books (no DOI needed, already formatted correctly, just verify)
BOOKS = [
    "Akin, D. E. (2010). Industrial Applications of Natural Fibres. Chichester: Wiley.",
    "Cohen, J. (1988). Statistical Power Analysis for the Behavioral Sciences, 2nd ed. Hillsdale, NJ: Erlbaum.",
    "Mohanty, A. K., Misra, M., and Drzal, L. T. (2005). Natural Fibers, Biopolymers, and Biocomposites. Boca Raton: CRC Press.",
    "Pizzi, A. (1993). Wood Preservation. London: Spon Press.",
    "Wakelyn, P. J., Bertoniere, N. R., French, A. D., Thibodeaux, D. P., Triplett, B. A., Rousselle, M.-A., et al. (2006). Cotton Fiber Chemistry and Technology. Boca Raton: CRC Press.",
]
```

## TASK

1. For each entry in REFS_WITH_DOIS, call CrossRef API: `https://api.crossref.org/works/{DOI}`
2. Extract the article title from `response.message.title[0]`
3. Convert title to sentence case
4. Format as: `Authors (Year). Title. Journal Volume, Pages. doi: DOI`
5. For entries with `doi: None`, search by author+year+journal to find the title
6. For BOOKS entries, keep as-is but verify city+publisher format
7. Output the complete formatted reference list in alphabetical order
8. Save to `formatted_references.txt`

## OUTPUT FORMAT
One reference per line, alphabetically sorted, ready to paste into the DOCX:

```
Akin, D. E. (2010). Industrial Applications of Natural Fibres. Chichester: Wiley.
Armentrout, P. B., Kickel, B. L., and Aristov, N. (2003). [TITLE FROM CROSSREF]. J. Phys. Chem. A 107, 8904-8914. doi: 10.1021/jp0147971
...
```

## VERIFICATION
After generating, count entries (should be 51) and verify:
- Every entry has an article title (except books which have book titles)
- Every journal entry has volume and page/article-ID
- DOIs are present where available
- Alphabetical order is correct
