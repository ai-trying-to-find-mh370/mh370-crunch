How Common are Noise Sources on the Crash Arc of Malaysian Flight 370? 

Ed Fenimore 

National Security Education Center 

Thomas Kunkle 

EES-17 

Richard Stead 

EES-17 

LA-UR 14-28179 


# **Abstract** 

Malaysian Flight 370 disappeared nearly without a trace. Besides some communication handshakes to the INMARSAT satellite, the Comprehensive Test Ban Treaty monitoring system could have heard the aircraft crash into the southern Indian Ocean. One noise event from Cape Leeuwin has been suggested by Stead as the crash and occurs within the crash location suggested by Kunkle at el.  We analyze the hydrophone data from Cape Leeuwin to understand how common such noise events are on the arc of possible locations where Malaysian Flight 370 might have crashed. Few other noise sources were found on the arc. The noise event found by Stead is the strongest. No noise events are seen within the Australian Transportation Safety Board (ATSB) new search location until the 10<sup>th</sup> strongest event, an event which is very close to the noise level. 


# **Introduction** 

Malaysian Flight 370 disappeared somewhere in the southern Indian Ocean.  INMARSAT satellite data has been used by the Australian Transportation Safety Board (ATSB) to derive a search area near -29 degree latitude, -99 degree longitude (see ATSB Transport Safety Report AE-2014-054). The INMARSAT data consists of communication times that can be turned into distances from the satellite which can give arcs on the Earth where MF 370 was at the time of the attempted communication. Fitting to those times can give a crash location which depends crucially on where one assumes the plane started to move south. Using a different starting location, that same data has been used by Kunkle et al to derive a location much further south: -40 degree latitude, -83 degree longitude (see Los Alamos report LA-UR 14-25015). 

Other data has been searched for clues that might give the final location of the plane. Stead analyzed hydrophones that are a part of the Comprehensive Test Ban Treaty (CTCB) International Monitoring System to detect nuclear explosions (see Stead, Los Alamos report LAUR 14-24972). Stead found a candidate noise event near the Kunkle et al location in the Cape Leeuwin hydrophone data. That event was near (in time) to an Antarctic ice event which is why it might have gone unnoticed. 

The purpose of this paper is to determine how common the Stead-like noise events are. If they are very common, the association with the Kunkle et al final location is not significant. 

# **Data Processing** 

We used the same data as Stead. The Cape Leeuwin hydrophone station consists of three hydrophones arranged in a triangle at a depth in the ocean that places them in the SOFAR channel where noise can propagate huge distances. The triangle provides a way to find a direction to the location of a noise source. Depending on the direction to the source, one of the three hydrophones will be hit first, then another, then the third. 

The hydrophone data consisted of 532,505 samples (each 0.004 sec) for each of the three Hydrophones. Thus, the duration of the data set was 2130 sec with a Nyquist frequency of 125 Hz. Stead concluded that the best frequency range to use was 10 to 20 Hz. We filtered the data with an 11<sup>th</sup> order, 10-20 Hz Butterworth filter. 

Normally one uses cross-correlations between the three hydrophone signals to determine a direction to a noise source. If one has two sets of three hydrophones, triangulation can be used to determine a unique location for the noise. We do not have two sets of hydrophones. However, we can assume a location/time and determine how strong the signal would be if it came from that location/time. We will investigate all locations/times consistent with the final INMARSAT communication time, that is, an arc through the southern Indian Ocean. Some of the 


INMARSAT times are separated by an hour implying that they were due to some scheduled attempts to communicate with the plane. The last time (at 00:19 UTC on March 8 2014) is thought to be initiated by the plane’s engines because something was going wrong such as running out of fuel. Considering the time it might take for the airplane to fall from 33,000 ft, we use 1215 sec UTC on March 8 2014 as the time it hit the ocean. We give the arc some width (+/0.5 degree) to accommodate uncertainties in the crash time and the distance from the satellite to the plane. 

Figure 1 shows how we processed the data. We, in turn, selected each point on the arc. We calculate the three propagation times (∆T1, ∆Τ2, ∆Τ3) from the selected point on the arc to the three hydrophones using a sound speed of 1.466 km/sec in the SOFAR channel. The red, green, and blue line in the insert on the right shows the data as recorded. The red, green, and blue lines in the insert on the left shows the data shifted by ∆T1, ∆Τ2, and ∆Τ3. The insert on the left shows the alignment of the three signals if they originated at the selected latitude, longitude, and time. We call these the de-propagated signals. Once we have the de-propagated signals at a location, we need a measure of how strong the noise is. Although several formulations are possible, we use the sum of the three cross-correlations over a coherence time, ∆Τcoh. That is, the measure of the de-propagated noise strength at latitude θ and longitude ψ is 

_T_ 0 +∆ _Tcoh S_ ( θ , ψ ) = ∑ _P_ 1( _Ti_ + ∆ _T_ 1) _P_ 3( _Ti_ + ∆ _T_ 2 ) + _P_ 1( _Ti_ + ∆ _T_ 1) _P_ 3( _Ti_ + ∆ _T_ 3) + _P_ 2 ( _Ti_ + ∆ _T_ 2 ) _P_ 3( _Ti_ + ∆ _T_ 3) _Ti_ = _T_ 0 −∆ _Tcoh_ 

Where _Pi_ is the signal at the hydrophone, _T0_ is the crash time (1215 sec on March 8), and we used 2 sec for the coherence time. 

The largest signal during the 2130 sec of data was identified as an Antarctic Ice event by Stead. This occurred between 3124 and 3126 sec on March 8 in hydrophones 1 and 3 and between 3123 and 3125 sec in hydrophone number 2. For most of the processing we set those points to zero since it is known that they did not come from the arc. 




<!-- Start of picture text -->
�Tcoh<br>3116 3117 3118 3119 3120 3121 3122 3123<br>Time at hydrophones after O hr (sec)<br>ΔT1<br>ΔT3<br>Latitude, Longitude,<br>Crash time<br>3<br>Hydrophones<br><!-- End of picture text -->

**Figure 1:** The processing to produce the hydroacoustic signal on the arc. 

# **Results** 

Figure 2 shows _S(_ θ,ψ) for hydrophone data with the Antarctic ice event zeroed out. The strongest point has a magnitude of 1.53E-7. We mark all points with magnitudes greater than 1.0E-7 with a red “+”. There are 26 of them in three groups. The 14 largest points form a cluster at the southern end of the arc (near -41 degree latitude, -83 degree longitude). These are within the area identifier by Kunkle et al as the likely crash location. There is a cluster near -40 degree latitude, -85.5 degree longitude that contain the next 7 largest points and a cluster of 5 points with the smallest points of the top 26 near -32 degree latitude, -96 degree longitude. 

The Antarctic ice event is, by far, the largest event in the data. If we include it, it only adds one point  (at -40.32 degree latitude, -82.99 degree longitude) above 1.0E-7. Its magnitude makes it the 10<sup>th</sup> largest point and its location is north and slightly west of the cluster of 14 points.  The 


fact that the ice event has such a small effect even though it is the largest signal indicates that our de-propagation technique is effective in isolating the signals on the arc. 



<!-- Start of picture text -->
2e+07<br>-27<br>ATSB new<br>1.5e+07<br>-29 search area<br>1e+07<br>-31<br>Latitude -33 5e+06<br>-35<br>0<br>LANL Location<br>-37<br>-5e+06<br>-ε-<br>-1e+07<br>-41<br>-1.5e+07<br>-83 -85 -87 -89 -91 £9- -95 -97 66- -101<br>Longitude<br><!-- End of picture text -->

**Figure 2:** The noise sources of the arc down to a level of 1E-7. The strongest cluster is within the LANL location, the second strongest is nearby at -40 latitude, -85.5 longitude, and the third strongest cluster is near, but not in, the ATSB search area. 

We also ran the analysis using crash times that were -30 sec and +30 sec relative to our best estimated crash time of 1215 sec on March 8<sup>th</sup> 2014. The results are basically the same: 3 clusters of ~ 26 points above 1.0E-7. Effectively, our use of an arc that is 1 degree wide covers variations in the crash time as well. 

Figure 3 is the same as Figure 2 except we have marked with a red “+” all points with magnitudes greater than 0.75E-7. There are 80 such points in 10 clusters. Within the ATSB search area there is one cluster with 2 points which were the 79<sup>th</sup> and 80<sup>th</sup> ranked points. In Figure 4 we show the 2130 sec of data that was analyzed and mark where the first three clusters and the weakest cluster in Figure 3 come from. Note that the third strongest cluster (from ~ 2380 sec) is not the third strongest noise recorded at the hydrophones. There are much 


stronger noise at ~ 2900, 3120, and 3270 sec.  This is another indicator that our de-propagation technique is effective in isolating the signals on the arc. 



<!-- Start of picture text -->
2e+07<br>-27<br>1.5e+07<br>-29<br>1e+07<br>-31<br>Latitude -35-3 5e+06<br>0<br>-37<br>-5e+06<br>-3-<br>-1e+07<br>-41<br>-1.5e+07<br>-83 -85 -87 -89 -91 £9- -95 -97 66- -101<br>Longitude<br><!-- End of picture text -->

**Figure 3:** The top 80 strongest noise points on the arc, down to a level of 0.75E-7. 

The peak in Figure 4 associated with the 79<sup>th</sup> and 80<sup>th</sup> points in Figure 3 is quite small. That region has three small peaks and it is only the third and last peak that contributes to the 79<sup>th</sup> and 80<sup>th</sup> points. 




<!-- Start of picture text -->
79/80 3 1<br>↑ 2↓ ↓<br>2400 2600 2800 3000 3200 3400<br>Time at hydrophones after 0 hr (sec)<br><!-- End of picture text -->

**Figure 4:** The time series from the 3 hydrophones. Marked as 1, 2, and 3, are where the strongest cluster, the second strongest cluster, and the third strongest cluster come from. Also marked is the only source within the ATSB search box, which is the 70<sup>th</sup> and 80<sup>th</sup> strongest noise source. 

Our technique finds the strength of the noise sources on the arc. That does not mean that those noise sources are strongest on the arc. We further analyzed the strongest source (which resulted in the cluster of 14 points). We modified the data so that it was only nonzero within +/3 sec of the strongest source (I. e., near the data indicated by the “1” in Figure 4). In Figure 5 we found _S(_ θ,ψ) for all  points, not just those on the arc. There are two other places (in the circles in Figure 5) where _S(_ θ,ψ) is larger than it is on the arc. This does not mean that the source on the arc is false. The signals at the three hydrophones are not expected to be coherent. Thus, depending on how the peaks line up, there could be places where the ∆T1, ∆Τ2, and ∆Τ3 shifts give a larger cross-correlation. 




<!-- Start of picture text -->
2.5e+07<br>-27<br>-29<br>2e+07<br>-31<br>1.5e+07<br>-33<br>Latitude<br>-35<br>1e+07<br>-37<br>-39 5e+06<br>-41<br>-83 -85 -87 68- -91 -9 -97 66- -101<br>Longitude<br><!-- End of picture text -->

**Figure 6:** The strength of the strongest cluster off the arc. There are two locations (within the circles) where the signal is stronger than it is on the arc. 


# **Conclusions** 

We find that the noise event identifier by Stead (LA-UR 14-24972) is the strongest noise that occurred on the crash arc of Malaysian Flight 370.  That event occurs within the search area suggested by Kunkle et al (LA-UR 14-25015). Few other possible noise sources are seen on the arc. The 10<sup>th</sup> strongest cluster is close to the noise level and is the only source within the next search area suggested by the Australian Transport Safety Bureau (ATSB). 

Although the strongest event reconstructs onto the arc, it also reconstructs stronger at several locations well off the arc. That could be due to the lack of coherency at the hydrophones. 

