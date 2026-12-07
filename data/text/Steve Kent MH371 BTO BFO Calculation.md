# **M371 FLIGHT PATH CALCULATION [UPDATED Jan 1, 2018] sk999** 

The unredacted logs from flight MH371 on the morning of March 7, 2014 provide an opportunity to compare BTO and BFO predictions based on the known flight path with data collected from the same SATCOM unit as the accident flight.  Both BTO and BFO data that went through the IOR satellite are analyzed.  Additionally, BTO data that went through the POR satellite are analyzed.  (POR BFO data are not useful because we do not have measurement errors for the pilot signal that went through the POR). 

Richard took the time to decode the ACARS logs.  Rather than try to deduce the actual flight path as defined by waypoints and airways, I have used the ACARS data directly.  I have also used the weather data from the ACARS data rather than messing with the GDAS files.  Both wind and static air temperature are provided, and that is all that is really needed.  Calculated air speed is converted to true airspeed and to ground speed using the pressure altitude and temperature.  Several step climbs occur during the flight.  I have made an approximate calculation of the rate-of-climb based observing a change in altitude; however, this value is at best approximate.  It seems to work OK during the climb out of Beijing, but does not work well during the descent to Kuala Lumpur.  The DSTG eliminated all data outside of level flight. 

First from the OOOI reports, the timing is as follows: 

Leave gate at 1:01 Takeoff at 1:34 Touchdown at 7:28 Arrival at gate 7:37 

The complete ACARS data are given here: <u>mh371-acars.  The route of travel is a bit convoluted</u> and is not exactly along airways.  I have read that in China, aircraft are often told to fly offset routes, which would explain some of the convoluted behavior.  It means that one is entirely reliant on the ACARS data (unless one were to subscribe to FR24 and the route were available in the historical archive.) 

The flight path with parameters appropriate to the IOR satellite is given here: <u>mh371.par.  It is in</u> the format that I use for calculation.  Velocities are ground.  Headings are true.  [NOTE:  a prior version of this file had the wind direction reversed.] 

The BTO/BFO information has been extracted from the SU log.  Only R-channel data are used, but both the IOR and POR satellite are now included.  No channel-dependent offsets have been applied, unlike for MH370; the reason is that there are far fewer packets pre-takeoff (where the offsets were determined) for MH371.  The   BFO data between 6:59 and 7:28 are excluded because they occur during the descent and landing, where predictions are quite bad.  Another set of data between 7:36 and 7:58 and after 8:00 are excluded because they occurred when the AES transitioned to using the low-gain antenna, and for some reason those BFOs show offsets that vary from one log-on to the next.  The data file is here: <u>mh371.dat.  Note that anomalous</u> 


BTO values have now been corrected.  I am not solving for the flight path, so outliers are not yet a factor. 

Besides the flight path, two additional sets of information are needed: the satellite orbit and the SAT+EAFC correction.  I use my analytic model previously determined for the satellite, since, even though it is constructed from the Inmarsat table for the MH370 flight at the end of the day, orbital parameters change slowly, so it should still be OK.  As a cross-check, I have repeated the calculations with an orbit taken from a contemporaneous TLE set (both with and without the 0.8 degree offset in ascending node and argument of perigee applied; this offset corrects for a long-term perturbation that nominally needs to be applied.)  The choice of orbital parameters has only minimal impact on the BTO/BFO calculations and can be ignored. 

The SAT+EAFC correction is a little more interesting.  For MH370, I used Table 4 from Underwater Search to determine these values, since they are tabulated at almost all the interesting points in time.  However, for MH371, no such table exists.  However, Figure 11 of the Journal of Navigation article provides the relevant information for the entire day of March 7.  In order to understand exactly what is in this table, it is helpful to refer the the Miteq Technical Note 25T020 “ENHANCED AUTOMATIC FREQUENCY CONTROL FOR INMARSAT EARTH STATIONS”, Figure 8.  The input to the pilot receiver is the pilot signal after a frequency correction has been applied by the pilot receiver itself.  The signal from the aircraft has been through the same conversion chain as the pilot signal just before it is sent to the demodulators. The error in the pilot signal is the same as the error in the aircraft signal with the exception that it also includes the L-band uplink Doppler from Burum to the satellite, which is not present in the aircraft signal.  Thus, the uplink Doppler must be subtracted.  (Additionally, given the way that Inmarsat set up the frequency calculation, one must additionally subtract the C-band downlink Doppler from the satellite to Perth in order to get the quantity that matches Table 4.)  A digitized version of Figure 11 is given here: <u>eafc.dat.</u> 

For the POR, no EAFC data are available.  However, provided the satellite is not in eclipse and is not otherwise suffering temperature fluctuations, it is possible to make an approximate calculation of the correction.  The pilot is supposedly broadcast from Hulawei in Hawaii.  (A nice picture of the antenna can be seen on Google satellite view.)  I assume that the receiver suffers from the same flaw as the one used for the IOR satellite - the sign bit for the ground station is ignored and calculates a compensation signal that is incorrect.  The EAFC correction simply removes this incorrect compensation from the aircraft signal.  I find that the correction has an amplitude of 53 hz with a peak (positive) at 6:23:50 when the satellite is moving S to N.  Small drifts may still remain. 

The following figure shows the BTO and BFO predictions and measured points all on the same figure. 




<!-- Start of picture text -->
MH370 reconatructian<br>300 51104<br>2.5×10+<br>200<br>2×1D4<br>(zu)og<br>1D0<br>1.5×10Burst T i mng O f aet (microaeconda)<br>2 4 á<br>S<br><!-- End of picture text -->

Figure 1. BTO/BFO predictions and measurements for MH371 through the IOR satellite. 

The BFO bias is 170 hz.  The BTO bias is the same as used for MH370. 

The next figure shows the BFO residuals.  (For clarity, the BTO residuals are shown separately). 


## BTO/BFO Residudle 



<!-- Start of picture text -->
20<br>BFO (h2)<br>a BTO/(20 micrapec)<br>10<br>Ral H<br>2 4 á<br>S<br><!-- End of picture text -->

Figure 2. BFO residuals through the IOR satellite. 

The altitude is overplotted in magenta in order to show where climbs occur.  The first and last points are at the gate in Beijing and Kuala Lumpur respectively.   The BFO residuals show a fair amount of scatter, with a possible offset of around 4 hz at 4 hr UT, but overall there is no evidence for a dramatic drift during the flight.  Some of the offsets are correlated with changes in R-channel frequency.  The rms residual (excluding points during the step climbs) is 2.8 hz.  If channel-dependents offsets are applied (as was done for MH370), the rms drops to 2.4 hz, the same as was found for MH370. 

The next figure shows the corresponding BTO residuals.  The vertical axis is in units of 20 microseconds (the quantization interval used by Inmarsat): 




<!-- Start of picture text -->
BTO/BFO Residudle<br>20<br>aBFO (hz)<br>a BTO/(20 micrasec)<br>10<br>Ranidual<br>2 4<br>S<br><!-- End of picture text -->

Figure 3. BTO residuals through the IOR satellite 

There is a systematic drift in the BTO with a peak amplitude about 40 microseconds.  This drift disappeared when MH371 arrived at the gate in Kuala Lumpur.  Additionally, there are a few outliers with large (200 microsecond) residuals.   These turn out to be R600 points.  Omitting all R600 points, I find an rms error of 33 microseconds. 

One can clean up and enhance the IOR BFOs as follows: 

1. I include the T1200 values (to better match the available data for MH370) 

2. I apply frequency-dependent bias corrections as follows.  (Note that frequencies in common with MH370 have the same corrections). 

   - a. 36D7  -5 hz 

   - b. 3718   -5 hz 

   - c. 36D8  -5 hz 

   - d. 36D3  -4 hz 

   - e. 36E8  -1 hz 

   - f. 36E1  -4 hz 

3. I exclude data during climbs 

The following figure shows the residuals.  There is still a slight drift over time.  The raw rms residuals (after subtracting an overall constant) is 2.3 hz.  The residuals about the best-fit line are 2.0 hz.  One might be able to do better by eliminating data during the taxi phase before takeoff, but that has not been done. 


## Cimba, RB00 Excluded 



<!-- Start of picture text -->
20<br>10<br>àà<br>++<br>à<br>BFO Raaldual<br>α-a 2 4 6 日<br><!-- End of picture text -->

Figure 4. BFO residuals through IOR satellite after cleanup and adding T1200 values. 

The next figure shows the BTO/BFO computed and measured values for signals that went through the POR satellite.  The data file with BTO/BFO data is here: <u>por.dat.  The flight path</u> along with parameters appropriate for the POR satellite is given here: <u>por.par.  TLE for the POR</u> satellite were kindly provided by TS Kelso over at celestrak.com.  VictorI also provided orbital elements from a fit to a table computed by Duncan Steel; they are actually not in the form that I use internally, so I went back to the original data source.  I did use the table at duncansteel.com to verify that I was computing the orbit properly.  The TLE that I used is here: 

1 24674U 96070A   14066.81032905  .00000016  00000-0  00000+0 0  1729 2 24674   1.0321  78.0218 0004793 264.9297 292.2426  1.00271475 63036 

The ground station is at the same location, Perth, as for the IOR satellite.  For the nominal satellite orbit, I use a longitude of 178.5, which is a multiple of 1.5 degrees.  (According to the AMASS, the satellite nominal longitude is download to the AES and is quantized by this amount). 




<!-- Start of picture text -->
MH370 rsconstruetion<br>300<br>4.5×10+<br>200<br>(microaeconda)<br>(zu) u ag<br>1DD<br>3.5×10<br>Burst Timing O f aet<br>2 4 6<br><!-- End of picture text -->

Figure 5. BTO (blue/magenta) / BFO (red/black) predictions and measurements for MH371 through the POR satellite. The BFO predictions incorporate a predicted EAFC correction (but nothing extra for the satellite.) 

Finally, the BTO residuals are shown in the following figure: 


# BTO/BFO Residudta 



<!-- Start of picture text -->
20<br>aBFO (hz)<br>a BTO/(20 micrasec)<br>10<br>Rmnidual<br>2 4 6<br>5<br><!-- End of picture text -->

Figure 6. BTO residuals through the POR satellite. 

This time there seems to be an offset of about 40 microseconds in the BTO (relative to the values at the gate), and in the opposite sense of the drift seen in the IOR satellite; the two are not correlated in time.  No signals were received after 7 hr UT, so it is not possible to compare BTOs at arrival with those at departure.  At ZBAA, I experimented with the exact gate location (recently  MH371 departed from gate E10) but it seemed not to matter.  We do have the BTOs from after the 12:55 log-on; I will address those later. 

Finally, the next figure shows the BFO residuals.  An earlier version of this figure showed a prominent offset between the values before and after takeoff of about 10-12 hz.  However, this offset was likely due to using the wrong default longitude for 3-F2.  I note that the RockwellCollins manual says that it is 178 degrees; however, the AMASS manual says that values downloaded to the system table are quantized in 1.5 degree units, so the nearest whole value is 178.5 degrees, and that is what I use now.  The DSTG commented on the existence of these offsets in previous flights; it is not clear if the DSTG used both IOR and POR data are just the IOR.  [At least one of the power-on events in the Holland paper goes through the POR.] 

The fixed frequency bias is 175 hz, compared with 149.5 for the followon MH370 flight.  It has been noted elsewhere that the OCXO likely went through a recalibration before MH370, which would modify the bias. 




<!-- Start of picture text -->
eTa/BFO Residudla<br>20<br>10<br>Rmmidual<br>2 4 6<br><!-- End of picture text -->

Figure 7. BFO residuals through the POR satellite.  The magenta line shows the altitude, marking places where the aircraft was changing altitude.  Points in cyan are R600 values. 

One can clean up and enhance the POR BFOs as follows: 

4. I include the T1200 values (to better match the available data for MH370) 

5. I apply frequency-dependent bias corrections as follow: 

   - a. 36B3  -3 hz 

   - b. 36B7  -3 hz 

   - c. 36BF  +1 hz 

   - d. 36D4  -2 hz 

   - e. 36D6  -2 hz 

6. I exclude data during climbs 

The following figure shows the residuals.  Note that there is still a notable drift over time.  Since we do not have EAFC data for this satellite, it is not possible to determine if the drift is in the AES or in the satellite signal chain.  The raw rms residuals (after subtracting an overall constant) are 3.5 hz.  The residuals about the best-fit line are 1.7 hz.  One might be able to do better by eliminating data during the taxi phase before takeoff, but that has not been done. 




<!-- Start of picture text -->
Cimba, RB00 Excludad<br>20<br>10<br>+<br>BFO Raaidual<br>+22<br>+<br>2 6<br>5<br><!-- End of picture text -->

Figure 8. BFO residuals through POR satellite after cleanup and adding T1200 values. 

What can one conclude?  For the first time we have a complete set of BTO/BFO measurements for a flight where the flight path is well known.  Assuming that I have not screwed up the BTO calculation (a BIG IF - could someone else make an independent calculation?)  the BTO turns out to not be quite as well-behaved as we thought was the case from MH370.   These results are not entirely consistent with Figure 5.3 of Bayesian Methods.  Either I am doing something wrong, or the DSTG knows about some effect that we do not.  Second, the BFO data (once one scrubs them of known outliers) are about as well behaved as was deduced from the MH370 log. We are still waiting to see a situation where the drift is as systematic as is required for the uncommanded autopilot routes that end at -38 deg latitude. 

# CLIMB and DESCENT BFOs 

Some people have expressed an interest in seeing the climb and descent BFOs.  For climb, the BFOs are already included in the above figures for both the IOR and POR data.  I include zoomed-in plots here with the climbing phase marked explicitly: 





<!-- Start of picture text -->
1<br><!-- End of picture text -->


- Figure 9. BFOs during the ascent phase for both IOR and POR satellites.  [NOTE - the POR figure still needs to be updated to use 178.5 deg for the default satellite longitude.] 

These figures show the residuals between the data and the model.  The model includes an approximate estimate of the climb rate, and during ascent, it seems to do OK.  Note that ascent takes only 14 minutes. 

The descent phase is a different story.  Only the IOR satellite was used during descent.  The following is an expanded view of the residuals during that time. 



<!-- Start of picture text -->
BTO/BFO Residudla<br>8 aBFO (hz)<br>a BTO/(20 micrasec)<br>1<br>à<br>4<br>串 à<br>Rmmidual<br>Descent<br>5 3.5 6 B.5 7 7.3<br>S<br><!-- End of picture text -->

Figure 10. BFO for the IOR satellite during descent. 

Note the vertical scale has been expanded by a factor 3.  Note that there are two lengthy ACARS messages transmitted during the descent and more ACARS messages after the aircraft has landed.  The model assumes a constant rate of descent during each sequence of messages.  Nevertheless, the BFOs bounce all over the place.  The following is a blowup of the time of the first ACARS message at the beginning of descent: 




<!-- Start of picture text -->
BTO/BFO Residuals<br><!-- End of picture text -->



<!-- Start of picture text -->
8 aBFO(hz)<br>a BTO/(20 micrasec)<br>Rol<br>a.9s 7 7.05 7.1<br>5<br><!-- End of picture text -->

Figure 11. Blowup of Fig 10 around the time of Top of Descent 

An extra linear rate not included in the model is obvious.  Beyond that, the BFO bounces around with an envelope that is a bit fuzzing but seem to be about 20 hz.  Clearly,  descent at a constant rate is a bad assumption.  Granted, we do not know the actual descent mode used by the autopilot (FLCH or PATH or VS). 

Here is another study, where I divide all the data into 1-minute intervals and compute the rms BFO based on phase of the flight.  In the following table, I have the median and quartiles of the rms in a 1 minute period.  Channel-dependent biases have been applied to enable combining data from different channels. 

```
Ground 0.7 0.9 1.7 (n=92)
Cruise 0.7 1.1 1.6 (n=144)
Ascent 1.1 1.5 2.0 (n=44)
Descent 3.8 5.8 20.4 (n=60)
```

This study shows, once again,that, on short time scales, the BFO is quite well behaved except dudring the descent phase.  The rms variation during the 1st phone call was 1.3 hz. 

