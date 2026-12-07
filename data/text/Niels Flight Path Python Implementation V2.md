# **Python based implementation of MH370 explicit path generation employing polynomial fits to BTO and BFO derived input data.** 

_By: Niels Tas Date: 17/02/2021 (textual improvement made on 21/02/21)_ 

Previously I’ve published methods to generate MH370 flight paths based on numerical integration of the velocity vector (assuming level flight), which can be obtained by combining the interpolated BTO and BFO data and which only needs an assumed initial position at the start of the integration procedure [1]. I’ve recently implemented this procedure in Python, including an automated scan to estimate the most likely initial position. The initial position is first scanned from N0.0 – 14.0 deg latitude in steps of 0.2 deg. After selecting the initial position which results in the lowest track (angle) variance, a range of -0.2 - + 0.2 deg is scanned in steps of 0.01 deg latitude around this position as to find a more accurate value. 

The complete parameter scan procedure is as follows. First a navigation mode is selected (currently CTT). After this a loop is run for the offset in residual Doppler (D_O) in a certain range (currently -4.0 to 4.0 Hz), typically in steps of 0.5 Hz. For each value of D_O, a range of FLs from 310 to 410 hft is scanned in steps of 5 hft and for each of these FLs the optimal initial position is estimated through minimization of the track variance (in accordance with the selected navigation mode). Given the optimal initial position at each FL, for each of the seven thrust modes results are added to a “summary file”. Different thrust modes result in different values of the RMS error for the difference in calculated and expected TAS for each thrust mode. Meta-data for all path scanned to find the starting latitude for the most straight path at each FL is stored in a separate file (so one file for each combination of D_O and FL). An example can be accessed through [2]. The latter files typically contain about 2800 lines (one line per path); the summary file [3] contains about 2100 lines (one line per D_O, FL, Thrust mode  combinations). As we have 17 files for different values of D_O this amounts up to about 50k path calculations (more than double if we consider all iterations involved). The total calculation time for one navigation mode is 6 - 7 hours on a standard laptop (I5, 8 GB). 

To select the most interesting paths, a short script is used that selects paths with both the RMS(TAS) and the 19:41 aircraft weight (W) below a certain value from the summary file. The selection [4] for RMS(TAS) < 4 and W < 202.0 tonnes is composed of 24 paths. Each of the selected paths can easily be rerun based on the stored meta-data, as to re-obtain full path details. 

A detailed analysis of obtained results is ongoing, however based on the 24 selected paths we already see that this approach suggests a minimum range of latitudes between roughly S32.5 and S36.1 as the possible impact location, assuming that the aircraft crashed shortly after 00:19 and close to the “7<sup>th</sup> arc”. 

Adding CMT, CTH, and CMH to the navigation modes is ongoing work. Also the range of D_O values will be increased to -6.0 - +6.0 Hz. A wish is to add great circle paths as well, however I’m currently not sure if this can be easily implemented in the current script / procedure. Furthermore I’m currently checking different “evaluation intervals” ranging from 19:41 – 00:11, through 20:11 – 00:11 to 21:11 – 00:11. 

Furthermore, it would be interesting to evaluate the complete parameter space for a wider range of input polynomials, especially for D(t), as to account for possible errors in the measured BFO values as well as for drift in the reference oscillator frequency, resulting in errors in the assumed 150 Hz for the bias frequency. As there are hundreds, perhaps thousands of polynomials to be evaluated in such an approach and a more complete scan will take at least half an hour (on a fast PC) for each polynomial, this may result in quite a calculation challenge. 


Feedback and suggestions can be shared with the author via <u>niels44nl@gmail.com.</u> 

- [1] <u>https://www.dropbox.com/s/hm85aq161pfsx0s/MHsummary_Dec2019.pdf?dl=0</u> [2] <u>https://www.dropbox.com/s/uytbyustc1x7boi/paths_D_O%3D0.0_Nav%3D1_evaluate_21110011.csv?dl=0</u> 

- [3] <u>https://www.dropbox.com/s/eajlkwmkhqxwkgg/summary_evaluate_2111-0011.csv?dl=0</u> [4] <u>https://www.dropbox.com/s/flhzboswrxkaifj/select_evaluate_2111-0011.csv?dl=0</u> 


# **Appendix: Raw output plots of speeds and route of selected paths** 

# _Speed graphs_ 

Red: wind to east (shifted 550 kts up) Purple: wind to north (shifted 550 kts up) Green: expected TAS based on thrust mode Blue: ground speed 

Yellow: TAS based on ground speed + wind 

Path “1” (LRC, FL340, D_O = -3.0 Hz): 



<!-- Start of picture text -->
600<br>500<br>speed 400<br>300<br>200<br>2500 5000 7500 10000 12500 15000 17500 20000<br>time<br><!-- End of picture text -->



<!-- Start of picture text -->
10<br>Latitude-10<br>-20<br>-30<br>94.0 94.5 95.0 95.5<br>Longitude<br><!-- End of picture text -->

Path “5” (LRC, FL335, D_O = -2.0 Hz): 



<!-- Start of picture text -->
600<br>500<br>spesd 400<br>300<br>200<br>2500 5000 7500 10000 125001500017500 20000<br>time<br><!-- End of picture text -->



<!-- Start of picture text -->
10<br>0<br>Latitude-10<br>-20<br>-ε0<br>93.6 93.8 94.0 94.2 94.4 94.6 94.8 95.0<br>Longitude<br><!-- End of picture text -->


# Path “9” (ECON, FL325, D_O = - 1.5 Hz): 



<!-- Start of picture text -->
009<br>500<br>speed 400<br>300<br>200<br>2500 5000 7500 100001250015000 17500 20000<br>time<br><!-- End of picture text -->



<!-- Start of picture text -->
0<br>Latitude -10<br>-20<br>-ε0<br>93.6 93.8 94.0 94.2 94.4 94.6 94.8<br>Longitude<br><!-- End of picture text -->

Path “13” (ECON, FL320, D_O = -1.0 Hz): 



<!-- Start of picture text -->
600<br>500<br>speed 400<br>300<br>200<br>2500 5000 7500 10000125001500017500 20000<br>time<br><!-- End of picture text -->



<!-- Start of picture text -->
5<br>-10<br>Latitude-15<br>-20<br>-25<br>-30<br>-35<br>93.6 93.8 94.0 94.2 94.4 94.6 94.8<br>Longitude<br><!-- End of picture text -->

Path “16” (MRC, FL375, D_O = - 1.0 Hz): 



<!-- Start of picture text -->
600<br>500<br>speed 400<br>300<br>200<br>2500 5000 7500 1000012500 1500017500 20000<br>time<br><!-- End of picture text -->



<!-- Start of picture text -->
-5<br>Latitude-15-10<br>-20<br>-25<br>-ε0<br>-35<br>93.6 93.8 94.0 94.2 94.4 94.6 94.8<br>Longitude<br><!-- End of picture text -->


# Path “20” (MRC, FL370, D_O = 0.0 Hz): 



<!-- Start of picture text -->
600<br>500<br>spesd 400<br>300<br>200<br>2500 5000 7500 100001250015000 17500 20000<br>time<br><!-- End of picture text -->



<!-- Start of picture text -->
-5<br>-10<br>Latitude -15<br>-20<br>-25<br>-35<br>93.25 93.50 93.75 94.00 94.25 94.50 94.75 95.00<br>Longitude<br><!-- End of picture text -->

Path “24” (M078, FL355, D_O = 2.5 Hz): 



<!-- Start of picture text -->
600<br>500<br>spesd 400<br>300<br>200<br>2500 5000 7500 10000 1250015000 17500 20000<br>time<br><!-- End of picture text -->



<!-- Start of picture text -->
0<br>-5<br>-10<br>Latitude-15<br>-20<br>-25<br>-30<br>-35<br>9.5 92.0 92.5 93.0 93.5 94.0 94.5 95.0<br>Longitude<br><!-- End of picture text -->

