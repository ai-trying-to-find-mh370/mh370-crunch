# **MH370 Flaperon Inboard Hinge - Finite Element Analysis (FEA)** 

**by Tom Kenyon November 25, 2020** 

- 1.0 <u>Introduction</u> 

The purpose of this analysis is to provide FEA results for two (2) key Flaperon Hinge failure scenarios for the MH370 right-side Flaperon recovered at Reunion Island on July 29, 2015. 

- 2.0 <u>Study Approach</u> 

   - a. Develop 2D drawings of the Boeing 777 Flaperon composite body and hinge systems.  Using 2D drawings develop a 3D model of the Flaperon hinge and body system. 

   - b. Extract the inboard alloy hinge sub-assembly from the composite 3D model of the right-side Flaperon. 

   - c. Develop a Dassault Systèmes SOLIDWORKS® 3D model ( _Version 2017 x64 SP 2.0_ ) from the alloy hinge sub-assembly 3D Model. 

   - d. Inputs chosen for the alloy hinge FEA analysis include the following: 

      - Data for the study is largely based on careful analysis of publicly available photographs and a few public references to dimensions related to the Flaperon and its sub-assemblies. 

      - The alloy material selected for the SOLIDWORKS 3D model is T73651 metallurgical grade ( _European standard_ ). This is equivalent to metallurgical grade 7050 T7451 ( _American standard_ ).  Other alloy choices are available but this was chosen for the initial feasibility grade study. 

      - 7050 T7451 Tensile Yield = 68 ksi 

      - The temperature of the hinge alloy used in the FEA is set at -50<sup>o</sup> C (-58<sup>o</sup> F). 

   - e. Perform Finite Element Analysis using SOLIDWORKS Simulation Professional on the inboard Hinge System: 

      - <u>Case 1:</u> Cyclical, lateral ( _inboard - outboard_ ), movement of the Flaperon hinges. 

         - Upper Flaperon Hinge section fixed ( _Portion integral with the Flaperon main body_ .) 

         - Bottom Flaperon Hinge (pin-pivot) laterally loaded force _(inboard – outboard_ ) with fully-reversing loads ( _to simulate a Torsional Flutter scenario_ ) 

A simplified sketch of the torsional flutter movement was created to help convey the torsional concept and is provided at this link:  Concept Sketch 

- <u>Case 2:</u> Upward rotation of the Flaperon trailing soft-body edge _(to simulate_ _<u>Surface Contact</u> scenario_ ) 


3.0 <u>Torsional Flutter Scenario</u> (CASE 1) 



<!-- Start of picture text -->
Damage Percentage<br>4.545e+001<br>4.168e+001<br>3.790e+001<br>3.412e+001<br>3.034e+001<br>2.656e+001<br>2.278e+001<br>1.900e+001<br>1.522e+001<br>1.144e+001<br>7.659e+000 7<br>3.880e+000<br>1.000e-001<br><!-- End of picture text -->

- a. The percent alloy damage, calculated by the SOLIDWORKS torsional flutter simulation, indicates failure of the Inboard hinge’s forward and aft flanges near the hinge connection point at the Flaperon’s bottom exterior skin.  This result is highly consistent with the MH370 photographs of the recovered right Flaperon ( _see Exhibit 1_ ) 

- b. An additional detail is observed that further mimics MH370’s Flaperon inboard hinge.  The aft flange fails at a point lower in elevation compared to the forward flange.  The failure points of each flange is identified by the 

   - narrowest strip of low damaged flange. The projected high damage areas match the flange and web failures observed on both of MH370’s inboard and outboard Flaperon hinges. ( _see Exhibit 1_ ) 

- c. Note once the flanges reach a point of fatigue failure, the interstitial web simply fails along a path between the flange’s failures. ( _depicted by red line_ ) 

## **<u>Lower Inboard Side of MH370 Right Flaperon</u>** EXHIBIT 1 



( _Photo inverted for orientation clarity, ignore blue arrow from DGA report_ ) 


# 4.0 <u>Surface Impact Scenario</u> (CASE 2) 



<!-- Start of picture text -->
von Mise: (pi)<br>75,000.00<br>62,500.000<br>56,250.800<br>50,000.00<br>43,750.000<br>25,000.100<br>18,750.800<br>12,500.80<br>6,250.880<br>0.000<br><!-- End of picture text -->

- a. The grey colored portion represents the remaining soft-body portion of the Flaperon’s composite structure.  For the purpose of the FEA the strength of the composite construction is infinite to enable visibility of tension and compression loads on the alloy hinge. 



<!-- Start of picture text -->
TEAROUT<br><!-- End of picture text -->

- b. The FEA ran simulations of an upward force applied to the trailing edge to simulate Flaperon surface contact ( _purple arrow_ ). 

- c. Several FEA runs were made between 10 kips and 15 kips with similar results. 

- d. The top of the hinge system exhibits significant compression load in the aft position and a tension load where the aft portion of the hinge meets with the bottom of the Flaperon composite surface. 

- e. The bottom hinge connection shows a local tension failure (Tearout) and the PCU attachment exhibits compression damage. 


# 5.0 <u>Summary</u> 

The FEA analysis performed for the two scenarios results in two (2) distinct and opposing hinge failure modes. 

- The FEA hinge failure results for the Torsional Flutter scenario align with the photographic evidence available from the recovered right-side Flaperon of MH370. 

- Hinge damage characteristics anticipated from the Surface Impact scenario were not observed in the photographs of the recovered right-side Flaperon. 

Further FEA analysis can be performed on the PCU attachment area ( _shown below_ ) to provide further insight.  However, general observation of the PCU area damage in the photographs of the recovered right-side Flaperon indicate an additional FEA study would likely support the Torsional Flutter scenario. 

**<u>Annotated View of Inboard Side of MH370 Right Flaperon</u>** EXHIBIT 2 




# 6.0 References 

All websites/pages active as of November 24, 2020 unless otherwise noted.  If photographer is inadvertently improperly credited, please comment to allow for correction. 

## **<u>Exhibits:</u>** 

EXHIBIT 1 DGA Techniques Aéronautiques.  SAFETY INVESTIGATION REPORT MH370 (9M-MRO)APPENDIX 1.12A-2 - DEBRIS EXAMINATION ITEM 1 – FLAPERON Page 66 http://mh370.mot.gov.my/Appendix-1.12A-2-Item1Flaperon(Main).pdf (Unknown Photographer, Photoshop by author.) 

EXHIBIT 2 <u>http://www.digital-resource.com/wpcontent/plugins/wcache/images/DR%20NEWS-Urandir-c2be-19511621-h38522454-wide4c437e1a6f6f82c6efcf4b97f7d0b216a1be2865-s1100-c15.jpg</u> (Photographer believed to be Raymond Wae Tion, Photoshop by author.) 

## **<u>Acknowledgements:</u>** 

**The author wishes to thank a seasoned (** **_Mechanical PE_ ) colleague for the time invested in translating the 3D design models and 2D design drawings into a functional SOLIDWORKS 3D model, performing the various FEA runs, and technical consultation on the FEA results.** 

**Thank you to Don Thompson, Mike Exner, and Victor Iannelo for their consideration and contributions.** 

