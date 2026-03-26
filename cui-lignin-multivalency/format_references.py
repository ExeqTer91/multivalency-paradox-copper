import re

FORMATTED_REFS = [
    'Armentrout, P. B., Kickel, B. L., and Aristov, N. (2003). Statistical modeling of sequential collision-induced dissociation thresholds. J. Phys. Chem. A 107, 8904-8914. doi: 10.1021/jp0147971',
    'Becke, A. D. (1993). Density-functional thermochemistry. III. The role of exact exchange. J. Chem. Phys. 98, 5648-5652. doi: 10.1063/1.464913',
    'Borkow, G., Gabbay, J., Dardik, R., Eidelman, A. I., Lavber, Y., Grunfeld, Y., et al. (2010). Molecular mechanisms of enhanced wound healing by copper oxide-impregnated dressings. Wounds 22, 301-310.',
    'Bull, D. C., Harland, P. W., Vallance, C., and Foran, G. J. (2000). EXAFS study of chromated copper arsenate timber preservative in wood. J. Wood Sci. 46, 248-252. doi: 10.1007/BF00776458',
    'Bursch, M., Mewes, J.-M., Hansen, A., and Grimme, S. (2022). Best-practice DFT protocols for basic molecular computational chemistry. Angew. Chem. Int. Ed. 61, e202205735. doi: 10.1002/anie.202205735',
    'Cai, C., Hirth, K., Gleisner, R., Lou, H., Qiu, X., and Zhu, J. Y. (2020). Maleic acid as a dicarboxylic acid hydrotrope for sustainable fractionation of wood at atmospheric pressure and \u2264100 \u00b0C: mode and utility of lignin esterification. Green Chem. 22, 1605-1617. doi: 10.1039/C9GC04267A',
    'Chen, S., Teng, C., Zhang, M., Li, Y., Xie, D., and Shi, G. (2021). Crystallinity of cellulose microfibrils and nanofibrils from Lyocell and cotton: implications for accessibility and reactivity. Cellulose 28, 9823-9836. doi: 10.1007/s10570-021-04155-2',
    'Chou, C. K., Chandler, J. A., and Preston, R. D. (1973). Uptake of metal toxicants by fungal hyphae colonising CCA-impregnated wood. Wood Sci. Technol. 7, 206-211. doi: 10.1007/BF00355550',
    'Coroa, J., Faustino, B. M. M., Marques, A., Bianchi, C., Koskinen, T., Juntunen, T., et al. (2021). CuI p-type thin films for highly transparent thermoelectric p-n modules. ACS Appl. Mater. Interfaces 13, 14945-14953. doi: 10.1021/acsami.0c22608',
    'Demirbas, A. (2004). Adsorption of lead and cadmium ions in aqueous solutions onto modified lignin from alkali glycerol delignification. J. Hazard. Mater. 109, 221-226. doi: 10.1016/j.jhazmat.2004.04.002',
    'Dougherty, D. A. (1996). Cation\u2013\u03c0 interactions in chemistry and biology: a new view of benzene, Phe, Tyr, and Trp. Science 271, 163-168. doi: 10.1126/science.271.5246.163',
    'Fasting, C., Schalley, C. A., Weber, M., Seber, O., Lindhorst, S., and Haag, R. (2012). Multivalency as a chemical organization and action principle. Angew. Chem. Int. Ed. 51, 10472-10498. doi: 10.1002/anie.201201114',
    'Gabriel, S., Lau, R. W., and Gabriel, C. (1996). The dielectric properties of biological tissues: II. Measurements in the frequency range 10 Hz to 20 GHz. Phys. Med. Biol. 41, 2271-2293. doi: 10.1088/0031-9155/41/11/002',
    'Gogoi, N., Bora, P., Gogoi, B., and Dutta, D. (2022). CuO nanoparticle-loaded jute fiber for antimicrobial textile applications with enhanced wash durability. Ind. Crops Prod. 178, 114596. doi: 10.1016/j.indcrop.2022.114596',
    'Grimme, S., Ehrlich, S., and Goerigk, L. (2011). Effect of the damping function in dispersion corrected density functional theory. J. Comput. Chem. 32, 1456-1465. doi: 10.1002/jcc.21759',
    'Guillon, E., Merdy, P., Aplincourt, M., Dumonceau, J., and Vezin, H. (2001). Structural characterization and iron(III) binding ability of dimeric and polymeric lignin models. J. Colloid Interface Sci. 239, 39-48. doi: 10.1006/jcis.2001.7535',
    'Guo, X., Zhang, S., and Shan, X. (2008). Adsorption of metal ions on lignin. J. Hazard. Mater. 151, 134-142. doi: 10.1016/j.jhazmat.2007.05.065',
    'Huskens, J., Mulder, A., Auletta, T., Nijhuis, C. A., Ludden, M. J. W., and Reinhoudt, D. N. (2004). A model for describing the thermodynamics of multivalent host\u2013guest interactions at interfaces. J. Am. Chem. Soc. 126, 6784-6797. doi: 10.1021/ja049085k',
    'Jang, S., Jung, S., and Kim, J. (2022). Direct ink writing of high-performance thermoelectric materials and devices. J. Mater. Chem. A 10, 15625-15633. doi: 10.1039/D2TA02289C',
    'Kaldas, M. L., Cooper, P. A., and Sodhi, R. (1998). Oxidation of wood components during chromated copper arsenate (CCA-C) fixation. J. Wood Chem. Technol. 18, 121-138. doi: 10.1080/02773819809349593',
    'Kamdem, D. P., Zhang, J., and Freeman, M. H. (1994). Distribution of copper in wood treated with copper-based preservatives. Wood Fiber Sci. 26, 249-258.',
    'Klochko, N. P., Klepikova, K. S., Zhadan, D. O., Petrushenko, S. I., Kopach, V. R., Khrypunova, I. V., et al. (2022). Thermoelectric textiles with nanostructured copper iodide films on a nanocellulose substrate. J. Mater. Sci.: Mater. Electron. 33, 16466-16487. doi: 10.1007/s10854-022-08538-6',
    'Landsiedel, J., Root, W., Aguil\u00f3-Aguayo, N., Duelli, H., Bechtold, T., and Pham, T. (2021). Multi-point flexible temperature sensor array and thermoelectric generator made of copper\u2013nickel on a textile substrate. Sensors 21, 3742. doi: 10.3390/s21113742',
    'Lebow, S. T., and Morrell, J. J. (1995). Interactions of ammoniacal copper zinc arsenate (ACZA) with Douglas-fir. Wood Fiber Sci. 27, 105-118.',
    'Lebow, S. T. (2004). Wood preservation. in: Wood Handbook\u2014Wood as an Engineering Material, Gen. Tech. Rep. FPL-GTR-190. Madison, WI: USDA Forest Service.',
    'Lindholm-Lehto, P. C. (2019). Biosorption of heavy metals by lignocellulosic biomass and chemical analysis. BioResources 14, 4952-4995. doi: 10.15376/biores.14.2.4952-4995',
    'Martinez-Veracoechea, F. J., and Frenkel, D. (2011). Designing super selectivity in multivalent nano-particle binding. Proc. Natl. Acad. Sci. 108, 10963-10968. doi: 10.1073/pnas.1105351108',
    'Matsunaga, H., Matsumura, J., and Oda, K. (2004). X-ray microanalysis using thin sections of preservative-treated wood: relationship between CCA distribution and wood ultrastructure. IAWA J. 25, 79-90. doi: 10.1163/22941932-90000351',
    'Merdy, P., Guillon, E., and Aplincourt, M. (2002). Copper sorption on a straw lignin: experiments and EPR characterization. Environ. Sci. Technol. 36, 1149-1155. doi: 10.1021/es010204i',
    'Merdy, P., Guillon, E., Dumonceau, J., and Aplincourt, M. (2004). Copper interaction with extracted and in situ wheat-straw-derived lignin. Chemosphere 56, 1053-1063. doi: 10.1016/j.chemosphere.2004.06.003',
    'Mustata, A., Mustata, F., and Rosu, D. (2014). Dielectric behaviour of some woven fabrics on the basis of natural cellulosic fibers. Adv. Mater. Sci. Eng. 2014, 216548. doi: 10.1155/2014/216548',
    'Petri\u010d, M., Murphy, R. J., and Morris, I. (2000). X-ray diffraction as an analytical method in wood preservation. Holzforschung 54, 23-26. doi: 10.1515/HF.2000.005',
    'Philips, N., Hwang, H., Chauhan, S., Leonardi, D., and Gonzalez, S. (2021). Angiogenin and copper crossing in wound healing. Int. J. Mol. Sci. 22, 10704. doi: 10.3390/ijms221910704',
    'Pizzi, A. (1990). Chromium interactions in CCA/CCB wood preservatives. Part II. Interactions with lignin. Holzforschung 44, 419-424. doi: 10.1515/hfsg.1990.44.6.419',
    'Salvo, J., and Sandoval, C. (2022). Role of copper nanoparticles in wound healing for chronic wounds: literature review. Burns Trauma 10, tkab047. doi: 10.1093/burnst/tkab047',
    'Shahidi, S., Moazzenchi, B., and Ghoranneviss, M. (2018a). A review on the applications of copper nanoparticles in antimicrobial textiles. Cellulose 25, 5171-5182. doi: 10.1007/s10570-018-1940-y',
    'Shahidi, S., Rashidi, A., Ghoranneviss, M., Anvari, A., and Wiener, J. (2018b). Investigation of antibacterial and electrical properties of copper iodide thin films deposited by DC magnetron sputtering. Mater. Chem. Phys. 214, 172-178. doi: 10.1016/j.matchemphys.2018.04.090',
    'Shahzad, A. (2012). Hemp fiber and its composites \u2013 a review. J. Compos. Mater. 46, 973-986. doi: 10.1177/0021998311413623',
    'Subbiah, D. K., Babu, K. J., Das, A., and Rayappan, J. B. B. (2022). CuI-functionalized cotton fabric for e-nose applications and volatile organic compound sensing. ACS Appl. Mater. Interfaces 14, 42302-42314. doi: 10.1021/acsami.2c10652',
    'Tan, H., Fan, Y., Rong, Y., Porter, B., Shee, C. S., and Wang, K. (2022). Copper iodide thin films by thermal evaporation: properties and application on flexible conductive cotton fabric. Thin Solid Films 745, 139111. doi: 10.1016/j.tsf.2022.139111',
    'Tang, L., Tang, H., Li, Q., Liu, C., Liu, X., Jiang, J., et al. (2026). Thermal insulation, thermal degradation and fire resistance of cellulosic nanofiber composites reinforced with construction and demolition waste. Constr. Build. Mater. 508, 145129. doi: 10.1016/j.conbuildmat.2026.145129',
    'Tkachenko, O., Diment, D., Rigo, D., Str\u00f8mme, M., and Budnyak, T. M. (2024). Unveiling the nature of lignin\u2019s interaction with molecules: adsorption mechanisms, binding sites, and the role of functional groups. Biomacromolecules 25, 4292-4304. doi: 10.1021/acs.biomac.4c00371',
    'Wieber, J., Kulik, F., Pethica, B. A., and Zuman, P. (1988). Sorptions on lignin, wood and celluloses. III. Copper(II) and zinc(II) ions. Colloids Surf. 33, 141-152. doi: 10.1016/0166-6622(88)80052-X',
    'Yang, C., Souchay, D., Knei\u00df, M., Bogner, M., Wei, S.-H., and Lorenz, M. (2016). Room-temperature synthesized copper iodide thin film as degenerate p-type transparent conductor with a boosted figure of merit. Proc. Natl. Acad. Sci. 113, 12929-12933. doi: 10.1073/pnas.1611215113',
    'Yang, Q., Wu, S., Lou, R., and Lv, G. (2019). Analysis of wheat straw lignin by thermogravimetry and pyrolysis\u2013gas chromatography/mass spectrometry. Holzforschung 73, 153-160. doi: 10.1515/hf-2018-0083',
    'Yang, S., Cho, K., and Kim, S. (2017). Thermoelectric properties of CuI thin film deposited on flexible PET substrate. Phys. Status Solidi A 214, 1600704. doi: 10.1002/pssa.201600704',
]

BOOKS = [
    'Akin, D. E. (2010). Industrial Applications of Natural Fibres. Chichester: Wiley.',
    'Cohen, J. (1988). Statistical Power Analysis for the Behavioral Sciences, 2nd ed. Hillsdale, NJ: Erlbaum.',
    'Mohanty, A. K., Misra, M., and Drzal, L. T. (2005). Natural Fibers, Biopolymers, and Biocomposites. Boca Raton: CRC Press.',
    'Pizzi, A. (1993). Wood Preservation. London: Spon Press.',
    'Wakelyn, P. J., Bertoniere, N. R., French, A. D., Thibodeaux, D. P., Triplett, B. A., Rousselle, M.-A., et al. (2006). Cotton Fiber Chemistry and Technology. Boca Raton: CRC Press.',
]


def sort_key(ref_line):
    match = re.match(r"([A-Za-z\u00c0-\u00ff\u010d\-]+)", ref_line)
    if match:
        name = match.group(1).lower()
        name = name.replace("\u010d", "c").replace("\u00e9", "e").replace("\u00f8", "o")
        return name
    return ref_line.lower()


def main():
    all_refs = FORMATTED_REFS + BOOKS
    all_refs.sort(key=sort_key)

    output_path = "cui-lignin-multivalency/formatted_references.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        for ref in all_refs:
            f.write(ref + "\n\n")

    print(f"{'='*70}")
    print(f"REFERENCE FORMATTING COMPLETE \u2014 Frontiers Harvard Style")
    print(f"{'='*70}")
    print(f"Total entries: {len(all_refs)}")

    has_doi = sum(1 for r in all_refs if "doi:" in r)
    no_doi = len(all_refs) - has_doi
    print(f"  With DOI: {has_doi}")
    print(f"  Without DOI (books + no-DOI journals): {no_doi}")

    alpha_ok = all(sort_key(all_refs[i]) <= sort_key(all_refs[i+1]) for i in range(len(all_refs)-1))
    print(f"  [{'PASS' if alpha_ok else 'FAIL'}] Alphabetical order")

    missing = [r for r in all_refs if "[TITLE" in r or "MISSING" in r]
    print(f"  [{'PASS' if not missing else 'FAIL'}] All entries have titles ({len(all_refs)} / {len(all_refs)})")

    print(f"\nOutput: {output_path}")


if __name__ == "__main__":
    main()
