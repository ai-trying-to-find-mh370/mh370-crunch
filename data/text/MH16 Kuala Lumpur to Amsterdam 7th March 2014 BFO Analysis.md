# **Flight MH16 from Kuala Lumpur to Amsterdam BFO Analysis by Richard Godfrey** 

10th August 2019 

## **Introduction** 

Following on from Bobby Ulich’s, Victor Iannello’s and my earlier paper entitled “Blowin’ in the Wind - Scanning the Southern Indian Ocean for MH370” published on 30th June 2019, the question has arisen as to the validity of the Inmarsat Satellite BFO data as a reliable indicator of the MH370 flight path. 

## **Background** 

Inmarsat published a paper entitled “The Search for MH370” by Ashton et al. in The Journal of Navigation dated 4th September 2014. In Figure 15 they show the BFO data for the flight of MH16 from Kuala Lumpur to Amsterdam on 7th March 2014, the same evening as MH370 disappeared in the Southern Indian Ocean. Ashton et al. conclude “While the validation demonstrates the general accuracy of the BFO technique, it is important to note that agreement is only achieved with ±7 Hz accuracy during this flight, and to assume better accuracy for the measurements taken on MH370 would be unrealistic.” (Note: the Inmarsat Paper incorrectly denote the flight MH21, but a check of the timetable shows the correct flight number is MH16. Please see timetable extract in attachment). 

DSTG published a book entitled “Bayesian Methods in the Search for MH370” by Davey et al. dated 30th November 2015. In Figure 9.9 they show the Track, Altitude, Heading and Mach Speed of the same flight. DTSG remark “that this flight had the worst overall performance of the validation flights”. 

## **Method** 

I interpolated the BFO data points from the Inmarsat Figure 15 and compared the actual BFO to the predicted BFO at each point in time (see Fig. 1 below). I also interpolated the Track, Altitude, Heading and Mach Speed from the DSTG Figure 9.9 to reconstruct the flight path (see Fig.2 and 3 below). The details are given in an Excel Spreadsheet as attachment. It is important to note that the aircraft was not 9M-MRO, but an identical sister aircraft which was used by Inmarsat and DSTG for BFO validation purposes. 

## **Results** 

The standard deviation BFOR was 3.71 Hz. The maximum BFOR was +5.96 Hz and the minimum BFOR was -8.76 Hz, giving a peak-to-peak value of ± 7.36 Hz. The BFOR increased from -0.5 Hz to +0.9 Hz during the flight, which gives a slope of 1.4 Hz over 4.2789 hours or 0.3272 Hz/hour (see Fig.4 below). 




<!-- Start of picture text -->
230<br>17:02:27 18:18:46 19:43:23 20:44:36 21:19:11<br>17:08:10 18:31:26 21:12:15<br>220<br>17:12:39 18:58:22<br>17:17:33 19:31:37<br>210 17:22:02<br>17:27:45<br>200 17:33:04<br>17:37:09<br>17:51:50<br>190<br>BHO)(OHZ)180 18:04:29<br>173.1343 Hz<br>170<br>160 158.9552 Hz<br>Measured<br>150 152.9412 Hz Fredicted Hz<br>RredictedHz<br>140<br>16:00:00 17:00:00 18:00:00 19:00:00 20:00:00 21:00:00 22:00:00<br>Time (UTC on 7th March 2104)<br><!-- End of picture text -->

Figure 15. Burst Frequency Offset Validation (Amsterdam Flight). 

## **Fig.1 Interpolated BFO vs Time based on Imarsat’s Figure 15.** 



<!-- Start of picture text -->
45<br>40<br>35<br>30<br>VIKIT 27.8709°N 71.4246°E<br>IBANI 25.0004°N 76.7197°E<br>25<br>OPONI 21.7842°N 81.6400°E<br>20 DORIL 19.4259°N 84.2146°E<br>la t iude (degr e s)<br>15 VATLA 14.7347°N 89.3140°E<br>PPB 11.6497°N 92.7472°E<br>10 IGREX 9.7244°N 94.4167°E<br>MAPSO 8.0583°N 97.2156°E<br>5.8108°N 99.1176°E<br>5<br>2.7703°N 101.7647°E<br>30 40 50 60 70 80 90 100 110 120<br>longitude (degrees)<br><!-- End of picture text -->

## **Fig.2 Interpolated Track based on DSTG’s Figure 9.9.** 

2 Page: 




<!-- Start of picture text -->
40 34,000 feet<br>32 , 000 feet<br>30,000 feet<br>30<br>altitude (kf e t)20<br>16:36:20 17:14:52 18:00 19:51:12 21;00 00:00<br>17:01:06 17:36:49 18:26:58 19:11:34 21:00:00<br>340<br>320°<br>32 0<br>300 311.5°<br>300°<br>296.5°<br>280<br>heading (degr e s true) 18:00 21:00 00:00<br>0.9<br>0.8195 0.8195<br>0.8091<br>0. 8<br>Mach number<br>0.7<br>18:00 21:00 00:00<br>time<br><!-- End of picture text -->

## **Fig.3 Interpolated Altitude, Heading and Mach Speed based on DSTG’s Figure 9.9.** 



<!-- Start of picture text -->
MH16 KUL to AMS 7th March 2014<br>Error BFOR (Hz) vs Time<br>Time Calibrated 10.0<br>Seconds BFO<br>(UTC) (Hz) 9.0<br>61347.000 -0.7030 8.0<br>61690.000 2.6949 7.0<br>62092.000 4.6006 6.0<br>62218.000 5.9600 5.0<br>62522.000 -6.7025 4.0<br>62865.000 -8.7621 3.0<br>63184.000 -0.8385 2.0<br>63429.000 -1.1529 1.0<br>64310.000 -0.0211 0.0<br>65069.000 -1.3851 BFOR (Hz) -1.0<br>65926.300 0.6193 -2.0<br>66696.300 -0.4160 -3.0<br>68545.000 4.1612 -4.0<br>70297.000 1.8767 -5.0<br>71002.000 -3.0423 -6.0<br>74676.000 3.3979 -7.0<br>76335.000 0.7686 -8.0<br>76751.000 -1.0564 -9.0<br>Mean -0.0000 -10.060000 65000 70000 75000 80000<br>Std Dev 3.7100 Time UTC (seconds)<br><!-- End of picture text -->

**Fig.4 BFOR vs Time (full dataset in attached Excel).** 


## **Discussion** 

The standard deviation BFOR of 3.71 Hz is within the limit of 4.0 Hz applied by Bobby Ulich, Victor Iannello and myself for MH370 flight modelling. 

The peak to peak value of ± 7.36 Hz is close to the value adopted by Inmarsat of ± 7.0 Hz. It is important to note, that the peak value only occurred during a turn. 

The BFO slope of 0.3272 Hz /hour would give around 16 Hz offset after 49 hours. This value is close to the 48 hour re-calibration limit of 16 Hz, experienced in practice in operations. The slope over a 7 hours 38 minutes flight would potentially result in around a 2.5 Hz offset. If one estimated an additional 1.1 Hz for MH370, not included in the standard deviation of the BFOR from the MH16, then a cautious BFOR limit might be 4.8 Hz. 

Using a BFO Offset of 150 Hz, the mean BFOR was -27.15 Hz. An adjustment of the BFO Offset to 177.15 Hz reduced the mean BFOR to 0.0 Hz, but of course does not affect the standard deviation. It is interesting to note that the BFO Offset of MH371 was 171.64 Hz, which was re-calibrated on the ground in Kuala Lumpur before the MH370 flight to 150 Hz. The BFO Offset used for the satellite Channel 4 during the MH370 Flight is 149.83 Hz. We assume that the BFO Offset was not altered in flight by the SDU reboot. 

## **Conclusion** 

The BFOR mean value should not be used as an indicator of MH370 flight path as it is subject to an increasing BFO Offset during flight. 

The BFOR standard deviation is a reliable indicator of the MH370 flight path within a limit of 4.8 Hz. 

It is important to note that the peak BFOR can be ± 7.4 Hz during turns. 


## **Attachment** 

MAS Timetable 01DEC2013 to 29MAR2014 KUL to AMS MH16 departure 23:59 (local time) arrival 06:35 (local time). (Note: MH9016 is a code share KLM flight). 



<!-- Start of picture text -->
oneworld<br>malaysiaairlines<br><!-- End of picture text -->



<!-- Start of picture text -->
TIMETABLE<br>01 December 2013 - 29 March 2014<br>From KUALA LUMPUR (INTERNATIONAL AIRPORT) (KUL)<br>UTC + 0800<br>To Abu Dhabi (AUH)<br>1234567 03250645MH9491332 NONSTOP<br>NONSTOP<br>To Adelaide (ADL)<br>20DEC 17JAN520450615*MH137 772 CY NONSTOP<br>1234567 22300815*MH139 333 CY NONSTOP<br>To Alor Setar (AOR)<br>123 07200815 MH1202 NONSTOP<br>12345671230@1325 MH208 NONSTOP<br>1234 672010@2105 MH1252 NONSTOP<br>5 2030①2125 MH1252 734 NONSTOP<br>To Amman (AMM)<br>2 4 67 21550615*②MH796738CY 2300 BKK 0030*MH9463 330 CY<br>13 5 22200615*②MH9195330CY 1STOP<br>To Amsterdam (AMS)<br>1234567 2345 0555* NONSTOP<br>1234567 23590635* MH16 772 NONSTOP<br><!-- End of picture text -->

Page: 

