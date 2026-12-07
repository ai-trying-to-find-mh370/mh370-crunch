## **Summary of MH370 path estimates obtained through interpolation of the BFO and BTO data after 19:41 UTC** 

Author, date, contact email: Niels Tas, 29/12/2019, <u>niels44nl@gmail.com</u> 

## **Introduction** 

In this short note I summarize my approach and results regarding MH370 path estimates (mainly based on three papers [1, 2, 3] which are included as appendix), with the aim to formulate a recommendation for a future, continued search effort. 

## **Summary and discussion of approach and results** 

In the first two papers [1, 2] I use the notion that if the _BTO_ and _BFO_ would be known at each moment in time after a certain initial time _t_ 0 and initial position **_p_** 0, it would be possible to uniquely find the path followed by MH370 under the assumption of level flight at a defined altitude. Practically, I work with the residual Doppler data _D_ (the uplink frequency Doppler shift including the Doppler pre‐compensation implemented in the aircraft Satcom system) instead of the _BFO_ data. The _BTO_ and _D_ data combined is enough to define a 2D velocity vector (typical expressed as the ground speed in combination with the local track), which can be integrated numerically to find the path. In the first paper (dated Oct. 10<sup>th</sup> 2017) I demonstrate this procedure for a spherical earth approximation, in which case the velocity vector can be found through an analytical procedure. To be able to follow this procedure we need a value for the _BTO_ and _D_ at each moment in time, which is obtained by low order polynomial interpolation of the sparse data. In addition to the level flight assumption, it is another major assumption that these polynomials properly represent the _D_ and _BTO_ data at each moment in time, would this data have been measured following the usual procedure. This assumption is only valid if no major maneuvers took place between the roughly hourly “pings”. Obviously, circling would not be captured by this procedure; a slight kink in the path would not be perfectly captured by the proposed procedure, but is expected not to completely ruin it either. To generate a path we need an initial position **_p_** 0. It turns out that the shape (lateral curvature) of the path is extremely sensitive to this position. Typically I fix it by optimizing towards a (near) straight path, through minimizing the RMS path curvature or the variance of the track (based on all track angles for the 10s time steps) through variation of the initial position. This is the third major assumption, which effectively ignores possible path solutions based on CMT, CTH, CMH navigational modes as well as great circle paths which are far off from a meridian.  Note that in the first paper [1] I use the values for the whole 19:41 – 00:19 time interval to “straighten” the paths. In the second [2] and third paper [3] I limit the path curvature data used to find **_p_** 0 to other intervals, typically 20:41 ‐ 00:11, 21:11 – 00:11 or even 22:11 – 00:11, as the results of the first paper [1] could suggest that some maneuvering was perhaps still ongoing in at least the first hour after 19:41. Note that the final three hours of the flight typically correspond to the flight path portion at latitudes south of Cocos (Keeling) Islands. It is important to realize that the path “straightening” is carried out by variation of the 


initial position only. If the combined _BTO_ and _D_ curves would actually represent a strongly curved path, most likely the followed procedure will not be very successful in producing a near straight path. 

An important aspect potentially impacting the results of the first two papers is the possible drift of the reference oscillator frequency, accounted for through a change in the so called bias frequency used in the transformation from _BFO_ to _D_ . The interpolation procedure can deal with possible random errors in the _D_ data points, however will not properly “capture” this drift effect. To account for possible drift in the bias frequency value, a linear offset function to the interpolated _D_ vs. time curve was introduced in the first paper [1]. Paths were generated for nine different linear offset functions resulting in a range of 00:19 latitudes between S31 and S38 degrees for a maximum offset between ±4 Hz. For zero Hertz offset, a path was found with a track close to 181 degrees (true) and a 00:19 latitude of S34.9 degrees. Note that a few tenths of degrees error in latitude can be expected only due to the spherical earth approximation. It was observed that in the majority of the calculated paths, the groundspeed showed a declining trend in the final two or three hours up to 00:19, which led to the hypothesis that perhaps a LRC auto‐ throttle setting had been used in final hours of the flight. Testing and exploring this hypothesis was one of the main aims of the second paper [2]. 

In the second paper [2], first of all, an improvement was made to increase calculation accuracies by implementing an elliptical earth model using the WGS84 coordinate system. As a consequence the analytical approach to find the velocity vector for given position and point in time could not be applied. Instead a full numerical procedure was developed in which, through PD type control loops, following of the _BTO_ curve was used for lateral navigation and following of the _D_ curve was used to modify the _GS_ for each 10s time step. A range of offsets, constant in time, was applied to the _D_ curve to account for possible reference oscillator drift. Generated paths were again straightened by varying the initial position **_p_** 0 for each of the offset values. To test the hypothesis of a LRC auto‐throttle setting the _GS_ at three moments in time (21:11, 22:41 and 00:11) was transformed into _TAS_ by correcting the local ground velocity vector by the local wind data based on historic data available for the particular night (7<sup>th</sup> /8<sup>th</sup> March 2014). The thus derived _TAS_ values were compared with LRC _TAS_ values predicted based on a fuel consumption model  and using relevant local 4D temperature data. Finally, the flight level ( _FL_ ) was varied as to minimize the RMS error based on two or three values for  _TAS._ Depending on the time interval considered for path “straightening” as well as the number of  _TAS_ values used three “optimal” paths were found with a 00:19 latitude ranging from S32.9 to S34.8 degrees and a track angle between 176.9 and 180.0 degrees true. Initial results for this method indicative for a path near 180 degrees in LRC mode were first reported and shared in March 2019 at Victor Iannello’s blog [4], while a first version of the second paper [2] was shared early June 2019 [5]. 

Given the potential inaccuracy of _BFO_ data due to oscillator drift it was decided to try a different approach using _BTO_ data only,  as described in the third paper [3]. _BTO_ data was used for navigational purposes, and predicted LRC Mach number ( _M_ ) used to calculate _TAS_ and _GS_ using 4D temperature and wind data. Again, variation of **_p_** 0 was used to minimize variance in the track angle. The procedure was applied for a range of _FL_ ’s and the “best fit” path found was for _FL_ 350 


and an average track of 180.0 degrees, selected based on the lowest value for the variance. The track from 20:41 to 00:11 varies between 179.2 and 181.0 degrees as lower and upper limits, and stays within 6 km east and west from the 00:11 meridian. 

## **Concluding remarks and recommendations** 

In summary, assuming level flight and LRC speed setting, it is possible to obtain a remarkable straight path at a track of 180 degrees when “navigating” by following the strongly non‐linear _BTO_ curve, just by variation of the initial position. The lowest variance in the track angle is found for a standard B777 cruise altitude _FL_ 350. While through my approach possible uniqueness of this path cannot be determined, the straightness of the found path in combination with the optimum at flight level 350 can be considered as an important clue that this calculated path is close to the path that generated the data. The indicated 00:19 latitude is S34.5 degrees. Note that a similar solution is found when combining the _BTO_ and _BFO_ data, and that all of this strongly depends on the proper “synchronization” of aircraft and satellite positions and velocities as well as on using the right (4D) wind and temperature data. The complexity of models and calculations involved makes it unlikely that _BTO_ and _BFO_ data could have been “artificially” created or manipulated, and result in such solutions. 

Based on the presented results [1, 2, 3] and their interpretation, the author recommends to consider S34.5 degrees on the “7<sup>th</sup> arc” as main center point for a future search effort. As the approach followed focused on obtaining the “best fit” solution, the current work does not provide any error margins on the 00:19 latitude found. Different polynomial fits, in accordance with known error characteristics of the _BTO_ and _BFO_ data, can be expected to result in slightly different flight path solutions. Furthermore, understanding and choosing between different possible end‐ of‐flight scenarios is important in defining the width of the area of interest along the 7<sup>th</sup> arc. It is a difficult and heavily debated topic, where a definitive and convincing conclusion has still not been reached. Finally, an in depth analysis of the deep sea sonar scan (meta)data should as well be part of the considerations when defining an area for a future search effort. 

The indicated 00:19 latitude is very close to the S34.4 degrees which was shared this summer as a key  preliminary result from an extensive study undertaken by Godfrey, Ulich and Iannello [6]. These authors have evaluated hundreds of possible flight paths with respect to their fit to the _BTO_ and _BFO_ data. A paper detailing this study and key results is awaited with great interest by many following and contributing to clarifying this tragic mystery. 


## **References** 

[1] Niels Tas, “Straight path solutions derived from the MH370 “Inmarsat” data (v0.9)”, October 10<sup>th</sup> 2017, <u>https://www.dropbox.com/s/0vt9unc8y0znwj3/Straight%20path_V0_9.pdf?dl=0</u> 

[2] Niels Tas, “MH370 path reconstruction based on polynomial interpolation of BTO and BFO derived data, v.1.5”, August 3rd 2019, <u>https://www.dropbox.com/s/mzclfjn5knhqb7b/WGS84_LRC_TT_report_v1_5.pdf?dl=0</u> 

[3] Niels Tas, “MH370 path reconstruction by combining a “LRC” speed profile with the “BTO” data, v. 0.9”, October 27<sup>th</sup> 2019. 

<u>https://www.dropbox.com/s/ykxvig1txbkfzl7/BTOplusLRC_V0_9.pdf?dl=0</u> 

[4] <u>http://mh370.radiantphysics.com/2019/03/03/mh370‐family‐member‐give‐us‐the‐ truth/#comment‐22264</u> and <u>http://mh370.radiantphysics.com/2019/03/03/mh370‐family‐ member‐give‐us‐the‐truth/#comment‐22323,</u> 

<u>https://www.dropbox.com/s/ralni6o1r2izoo7/MH370_TTpaths.pdf?dl=0</u> 

[5] <u>https://mh370.radiantphysics.com/2019/05/31/a‐new‐methodology‐to‐determine‐mh370s‐ path/#comment‐23535,</u> , <u>https://www.dropbox.com/s/aji9c4uug7m1jm1/MH370%20path%20reconstruction_polynomial _WGS84_LRC_TT report_v0_16.pdf?dl=0</u> 

, 

<u>[6] https://mh370.radiantphysics.com/2019/06/30/a‐comprehensive‐survey‐of‐possible‐ mh370‐paths/</u> 

## **List of abbreviations used** 

BFO Burst Frequency Offset BTO Burst Timing Offset D Residual Doppler shift CMH Constant Magnetic Heading CMT Constant Magnetic Track CTH Constant True Heading FL Flight Level GS Ground Speed LRC Long Range Cruise M Mach Number PD Proportional ‐ Derivative RMS Root Mean Square TAS True Air Speed 

## **Appendices: Refs [1, 2, 3]** 


# **Straight path solutions derived from the MH370 “Inmarsat” data (v0.9)** 

### **Preliminary note showing methodology and first results** 

### **By: Niels Tas** 

### **Date: 10th October 2017** 

### **1. Introduction / Methodology** 

Since the cause and background behind the disappearance of flight MH370 is still unknown, there is a need for data driven approaches in flight path reconstruction with a minimum number of assumption regarding flight control modes. I have therefore focused in the past three years at developing an explicit path generation tool that uses the Inmarsat BFO and BTO data as input, and only uses the assumption of no delays / circling / sharp turns made in the calculation time interval, and level flight condition. It turns out that to find a unique path solution we need to know an initial position of the aircraft at the start of the calculation interval. As it seems that this information is not available, at least not in the public domain, I have explored an additional assumption to constrain the problem: The aircraft flew a near straight path in the final hours of the flight. 

Note that in earlier reports I discussed flight paths leading to the “acoustic ping” area (S21 degrees latitude). These flight paths were strongly curved to the east in the final hours of the flight. Based on the results of the more refined debris drift studies, the S21 area now can most likely be excluded as the MH370 crash location. The origin of the acoustic “pings” remains unexplained. Research by the author indicates that the explanation these were related to fishery or marine animal tracking activities is unsatisfactory. 

The current note is based on the assumption that the Inmarsat data is authentic, and that the communicating AES was located in 9M‐MRO. 

The path generation method is based on the following notion: If the Doppler residual function _D_ ( _t_ ) as well as the time derivative d _r_ / d _t_ of the aircraft to satellite distance function _r_ ( _t_ ) are defined at all times _t_ of the interval for which the path has to be calculated, then the under level flight assumption and for spherical earth approximation we can calculate the aircraft velocity vector **v** p( _t_ ) at all times in the interval. Together with a starting position **_p_** 0 at the starting time _t_ 0 this is enough to find the path **_p_** ( _t_ ) and the end location **_p_** e by numerical integration. The relation between _D_ ( _t_ ) and the aircraft as well as satellite position and velocity vectors, has been derived by Henrik Rydberg [1]. In the current implementation we use the second order expression for _D_ ( _t_ ), which turns out essential for accuracy if one uses the updated nominal satellite position [2]. The required vector relations and derivation of the explicit expression for **_v_** p( _t_ ) are given in appendix A. As the **_p_** 0 for example at 19:14 UTC is unknown, we need an additional assumption to constrain the problem. The approach that is used here is to assume that the aircraft flew a near straight path in the final hours of the flight, straight being defined as a constant true track. The **_p_** 0 can then be found by minimization of the overall curvature of the path in the interval under consideration (19:41 – 00:19 UTC in this document). Mathematically we do this by minimizing the RMS of ( _t)_ under variation of **_p_** o, where  ( _t_ ) = d(track) / d _s_ and d _s_ is the path length in time interval d _t_ , which can be found from the aircraft velocity vector through d _s_ = _v_ pd _t_ . In all following calculations a flight level of 10 km is assumed in combination with a 6371 km radius of the earth. 


Despite that this approach yields unique flight path solutions, the reader should be warned that most likely and regrettably, due to limited accuracy of especially the BFO data, it cannot significantly help to identify a manageable search area. However, the section of the 7<sup>th</sup> arc indicated by the results in this note overlaps very well with the area indicated by the recent CSIRO debris drift studies. 

### **2. Assuming a fixed and known**  **_fbias_ and overall cancelation of random BFO errors** 

Initially, it  will be assumed that the BFO errors are random with a symmetric probability density. This assumption requires that there is no significant “structured” oscillator drift, at least not at the typical sampling time scale (~ 1 hour) and thus the value  _fbias_ = 150 Hz as given by Inmarsat [3] can be used for the complete flight time. It can be expected that random BFO errors will be partly averaged out by the low order interpolation use to derive the _D_ ( _t_ ) function, however a detailed mathematical analysis is needed to support this expectation. In this initial calculation it is assumed that random BFO errors fully cancel out. To derive the input function _D(t)_ we first calculate _D_ i = ∆ _F_ up,i +  _f_ comp,i from the measured values _BFO_ i at 19:41, 20:41, 21:41, 22:41, 23:14 and 00:11 UTC using the equation _D_ = _BFO_ – ( _F_ down +  _f_ sat +  _f_ AFC +  _f_ bias) [3], based on the values given by Ashton et al. [3], see table A1. Note that the potential error in Di due to rounding errors only in the term ( _F_ down +  _f_ sat +  _f_ AFC +  _f_ bias) based on tabulated values, could already amount up to 2 Hz. Note also that as the arbitrary time base a value _t_ = 0 s is defined at 18:22:12 UTC, the alleged moment of last radar contact. A third order polynomial fit to the _D_ i data points is implemented in Microsoft Excel, the result given in fig. 1, repeated as fig. A1. 



<!-- Start of picture text -->
D(t)<br>50 y=-1.71478194E-11x³ +8.87475363E-07x²-8.44430975E-03x-<br>40 1.66440689E+01<br>R2=9.94390243E-01<br>5000 10000 20000 25000<br>30 20 10 0 10 20 30 0 50<br><!-- End of picture text -->

Figure 1: _D_ vs. _t; t_ = 0 corresponds to 18:22:12 UTC at March 7<sup>th</sup> 2014, [s, Hz]. 

The BTO values were transferred into aircraft – satellite distance values _r_ i using standard BTO analysis, “Perth” location and BTO bias value [3]. A _r_ ( _t_ ) function which fits well to the data points (see table A2) has been found based on a third order polynomial (fig. 2, repeated as fig. A2). 




<!-- Start of picture text -->
r(t)<br>38000000<br>y = -7.6960725261E-08x³ + 6.8695876854E-03x²<br>37800000 6.7834754365E+01x+3.6918941130E+07<br>37600000 R2=9.9997918724E-01<br>37400000 (2)<br>37200000 -Poly. (r(t))<br>37000000<br>36800000<br>36600000<br>0 5000 10000 15000 20000 25000<br><!-- End of picture text -->

Figure 2: Interpolated r(t) function [s, m]. 

The procedure that is followed to find a unique flight path is to fix the initial aircraft position by minimizing RMS(( _t_ )). This is done manually by variation of the initial latitude in steps of 0.01 degree, and adjusting the longitude accordingly as to fit the _r_ ( _t_ ) curve. The resulting flight path and speed profile is given in fig. 3, the flight path and speed profile for +‐ 0.5 degree in latitude around that initial location is given in fig. 4. 



<!-- Start of picture text -->
Path lon, lat<br>v_p<br>-5 90 92 94 96 86 100 500<br>450<br>-10 400<br>-15 350<br>300<br>-20 250<br>-25 200<br>150<br>-30 100<br>-35 50<br>0<br>-40 1 2 3 4 5<br><!-- End of picture text -->

Figure 3: The unique flight path and speed profile assuming that there are only random BFO errors which fully cancel out due to the interpolation method used, and found by minimization of path curvature. Level flight assumption at 10 km altitude and earth radius of 6371 km. The 19:41 latitude is N0.8 degrees, the 00:19 latitude is S34.9 degrees. Speed profile in [hours after 19:41, knots]. 

### _Observations:_ 

‐ If we assume that the _D_ ( _t_ ) function found by interpolation accurately represents the Doppler residuals of the flight, we can find a unique flight path by the “straight path” constraint. The 19:41 latitude is N0.8 degrees, the 00:19 latitude is S34.9 degrees. The speed profile indicates an increasing ground speed in the first two hours after 19:41 UTC and a slightly decreasing ground speed in the final two hours of the flight. 

- The curvature of the path, the speed profile, as well as the terminus latitude are strongly dependent on a slight variation of the initial latitude. 




<!-- Start of picture text -->
5<br>0 Path lon, lat v_p<br>06 92 94 96 86 100 500<br>-5<br>450<br>-10 400<br>350<br>-15<br>300<br>-20 250<br>200<br>150<br>100<br>-35 50<br>0<br>-40 0 1 2 3 4<br>0 Path lon, lat v_p<br>85 87 89 91 95 700<br>-5<br>600<br>-10<br>500<br>-15<br>400<br>-20<br>300<br>-25<br>200<br>-30<br>100<br>-35<br>0<br>-40 0 1 2 3 5<br><!-- End of picture text -->

Figure 4: Flight path and speed profile for a starting latitude of N1.3 (top) and N0.3 degrees (bottom). Speed profile in [hours after 19:41, knots]. 


### **3. Introducing a linear offset to the D(t) function** 

In the previous section it was assumed that the _D_ ( _t_ ) function found by the polynomial fit to the _D_ i data points represents the actual Doppler residual of the flight. Here I explore the effect of the possible presence of significant errors in the _D_ ( _t_ ) function by adding a linear offset to this function and use a new function _D_ ’( _t_ ) = _D_ ( _t_ ) + _l_ + ( _m_ – _l_ )  ( _t_ – tl) / ( _t_ m – _t_ l). Note that _t_ l corresponds to 19:41 UTC and _t_ m to 00:11 UTC. The key results of using this new input function are listed in table 3. The corresponding flight paths and speed profiles are listed in appendix B. 

Table 3: Summary of key path calculation results 

|_l_|_m_|Lat 1941|Lat 0019|Av GS|GS 1941|Delta GS|Av Track|
|---|---|---|---|---|---|---|---|
|‐4|4|‐0.1|‐38.4|501|462|39|188|
|0|4|‐1.7|‐38.1|477|422|55|188|
|4|4|‐3.3|‐37.9|452|383|69|188|
|‐4|0|2.3|‐35.1|486|459|27|182|
|0|0|0.8|‐34.9|462|417|45|181|
|4|0|‐0.3|‐34.6|438|376|62|181|
|‐4|‐4|4.9|‐31.8|476|460|16|176|
|0|‐4|3.3|‐31.5|453|415|38|175|
|4|‐4|1.7|‐31.2|430|373|57|175|



_Observations:_ 

‐ There is a strong correlation between the offset variable _l_ and the GS at 19:41 UTC 

‐ There is hardly any correlation between the offset variable _l_ and the 00:19 UTC latitude, as well as with the average track. Changes in the _l_ values are compensated by changes in the 19:41 latitude, with the net effect that the 00:19 latitude is only very weakly affected. 

‐ The average track and 00:19 latitude are strongly correlated with the offset variable _m_ . 

### **4. References** 

[1] Henrik Rydberg, “MH370: Finding the Path “, 3 June 2014, <u>http://bitmath.org/mh370/mh370‐path.pdf.</u> [2] Samuel Davey, Neil Gordon, Ian Holland, Mark Rutten, Jason Williams, Bayesian Methods in the Search for MH370, Defence Science and Technology Group Australia, Springer Verlag, ISBN 978‐981‐10‐0378‐3. [3] Chris Ashton, Alan Shuster Bruce, Gary Colledge, Mark Dickinson, The Search for MH370, _Journal of Navigation_ **68** (2015), 1 – 22. 


### **Appendix A: Mathematical model** 

Define (vectors in bold): 

|**s**|satellite position (ECEF shifted to satellite nominal position)|
|---|---|
|**p**|aircraft position (ECEF shifted to satellite nominal position)|
|**vs**|satellite velocity (ECEF)|
|**vp**|aircraft position (ECEF)|
|p|distance aircraft to nominal satellite position|
|c|speed of light|
|f|transmitter frequency|
|D(t)|The (partially) compensated Doppler shift (“Fup+fcomp<sup>”</sup>[3]), also referred to as “Doppler<br>residual”.|



Note that **p** and **s** are defined in a translated ECEF reference system, having the origin shifted to the satellite nominal position **Os** (above N0, E64.5 at geostationary height). Currently we have used **Os** = (18337, 38445, 0) in ECEF [km], based on ref [2]. 

Eq. (1) which relates residual Doppler shift D(t) to aircraft and satellite positions and velocities for zero rate‐of‐climb (ROC) was derived by Henrik Rydberg [1]: 

(1/p<sup>2</sup> )( **s –** ( **s**  **p – s**<sup>2</sup> / 2) **p** ) **vp** =(cD(t)p) / f – **(p – s)**  **vs** (1) Define r(t) the distance between the aircraft and the satellite at each time t [1]: r(t) =  **p** ‐ **s**  (2) By differentiation of eq. (2) we find a second vector relation: **(p – s)**  **vp** = r(t)dr(t) /dt + **(p – s)**  **vs** (3) 

The aircraft is assumed to move at constant altitude. Using a spherical earth model (6371 km radius), we can write (“lat” = “latitude”, “lon” = “longitude”): 


**vp** = (‐vpsin(track)sin(lon)‐vpcos(track)sin(lat)cos(lon), vpsin(track)cos(lon) – vpcos(track)sin(lat)sin(lon), vpcos(track)cos(lat))) (4) 

Equations (1, 3, 4) are three relations which include the unknown **vp** . They can be combined to solve explicitly for **vp** ( **s, p,** D **,** r **,** dr/dt, **vs** ). Rewrite eq. (1) with the help of eq. (4) into: 

|asin(track)+bcos(track) = c’ / vp|(5)|
|---|---|
|With c’ the right hand side term of eq. (1). Rewrite eq. (3) with the help of eq. (4) into:||
|dsin(track)+ecos(track) = f / vp|(6)|
|With f the right hand side term of eq. (3). Combining eq. (5) and (6) gives:||
|vp<sup>2</sup>cos<sup>2</sup>(track)= (af – c’d)<sup>2</sup>/ (ae – bd)<sup>2</sup>and vp<sup>2</sup>sin<sup>2</sup>(track)= (c’e – bf)<sup>2</sup>/ (ae – bd)<sup>2</sup>|(7)|
|Which gives vpdirectly by using sin<sup>2</sup>(track) + cos<sup>2</sup>(track) = 1.<br>And:||
|track = sign(arcsin((c’e – bf) / (vp(ae – bd))))arccos((af – c’d) / (vp(ae – bd)))|(8)|
|The path is found by direct numerical integration:||
|**p**(t+t) =**p**(t) +**vp**t|(9)|



For the proposed calculation route we need a continuous parametrization of D, r, **vs** and **s** . In addition, r(t) needs to be differentiable. The satellite positions and velocities vs. time are well known and the parametrization currently used was derived by a polynomial fit to the positions and velocities provided by Inmarsat [3]. 

### _Interpolated D(t) function:_ 

A polynomial parametrization of D(t) has been chosen and was implemented in Microsoft Excel based on the measured values at 19:41, 20:41, 21:41, 22:41, 23:14, 00:11 UTC (table A1, figure A1). 


Table A1: Doppler residuals used in the analysis [s, Hz], based on table 9, ref. [3]. 

|_t_i|_D_i|
|---|---|
|4731|‐38|
|8333|‐37|
|11955|‐19|
|15550|5|
|17518|12|
|20928|39|





<!-- Start of picture text -->
D(t)<br>50 40 y =-1.71478194E-11x³+8.87475363E-07x²-8.44430975E-03x-1.66440689E+01<br>30 R2=9.94390243E-01<br>20<br>10<br>0<br>-10 5000 10000 20000 25000<br>-20<br>30-<br>-40<br>-50<br><!-- End of picture text -->

Figure A1: _D_ vs. _t; t_ = 0 corresponds to 18:22:12 UTC at March 7<sup>th</sup> 2014, [s, Hz]. 

### _Interpolated r(t) function:_ 

Based on the data points listed in table A2. 

Table A2: Reported [3] BTO values, and calculated aircraft ‐ satellite distances used in the analysis [s, s, m]. 

|_t_i|BTOi|_r_i|
|---|---|---|
|4731|11500|36745559|
|8333|11740|36786013|
|11955|12780|36954767|
|15550|14540|37238594|
|20928|18040|37803694|
|21437|18400|37862031|



The BTO values were transferred into aircraft – satellite distance values _r_ i using standard BTO analysis, “Perth” GES location and BTO bias value [3]. A _r_ ( _t_ ) function which fits well to the data points has been found based on a third order polynomial (fig. A2). 




<!-- Start of picture text -->
r(t)<br>38000000<br>= -7.6960725261E-08x³+ 6.8695876854E-03x²<br>37800000 6.7834754365E+01x+3.6918941130E+07 à<br>37600000 R2 =9.9997918724E-01<br>37400000<br>r(t)<br>37200000 -Poly. (r(t))<br>37000000<br>36800000<br>36600000<br>0 5000 10000 15000 20000 25000<br><!-- End of picture text -->

Figure A2: Interpolated r(t) function [s, m]. 


### **Appendix B: Graphs of the calculated paths and aircraft velocities for different linear offset functions** 

v_p in knots, time in hours since 19:41 UTC 

lon and lat in degrees 

### **l = ‐4, m = 4** 



<!-- Start of picture text -->
85 87 Path lon, lat 95<br>-5<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br>-40<br><!-- End of picture text -->



<!-- Start of picture text -->
v_p<br>600<br>500<br>400<br>300<br>200<br>100<br>0 1 2 3 4 5<br><!-- End of picture text -->

### **l = 0, m = 4** 



<!-- Start of picture text -->
85 87 Path lon, lat 95<br>-5<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br>-40<br><!-- End of picture text -->



<!-- Start of picture text -->
v_p<br>600<br>500<br>400<br>300<br>200<br>100<br>0<br>0 1 2 3 4 5<br><!-- End of picture text -->

### **l = 4, m = 4** 



<!-- Start of picture text -->
0<br>85 87 Path lon, lat 95<br>-5 v_p<br>500<br>-10 450<br>400<br>-15<br>350<br>-20 300<br>250<br>-25 200<br>150<br>-30<br>100<br>-35 50<br>-40 0 1 2 3 4 5<br><!-- End of picture text -->


### **l = ‐4, m = 0** 



<!-- Start of picture text -->
0 Path lon, lat<br>-5 85 87 89 91 ε3 95<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br>-40<br><!-- End of picture text -->



<!-- Start of picture text -->
v_p<br>600<br>500<br>400<br>300<br>200<br>100<br>0<br>0 1 2 3 4 5<br><!-- End of picture text -->

### **l = 0, m = 0** 



<!-- Start of picture text -->
5<br>0 Path lon, lat<br>-5 06 92 94 96 86 100<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br>-40<br><!-- End of picture text -->



<!-- Start of picture text -->
v_p<br>500<br>450<br>400<br>350<br>300<br>250<br>200<br>150<br>100<br>50<br>0<br>0 1 2 3 4 5<br><!-- End of picture text -->

### **l = 4, m = 0** 



<!-- Start of picture text -->
0<br>90 92 Path lon, lat98 100<br> 1.5 20 25 30<br>-40<br><!-- End of picture text -->



<!-- Start of picture text -->
v_p<br>500<br>450<br>400<br>350<br>300<br>250<br>200<br>150<br>100<br>50<br>0<br>0 1 2 3 4 5<br><!-- End of picture text -->


### **l =‐4, m = ‐4** 



<!-- Start of picture text -->
5<br>0 Path lon, lat v_p<br>90 92 96 86 100 600<br>-5<br>500<br>-10<br>400<br>-15<br>300<br>-20<br>200<br>-25<br>100<br>-30<br>0<br>-35 0 1 2 3 4 5<br>l = 0, m = ‐4<br>10<br>5 Path lon, lat v_p<br>500<br>-5 90 92 96 98 100 450<br>400<br>-10 350<br>-15 300<br>250<br>-20<br>200<br>-25 150<br>-30 100<br>50<br>-35 0<br>-40 0 1 2 3 4 5<br><!-- End of picture text -->

### **l = 4, m = ‐4** 



<!-- Start of picture text -->
0 Path lon, lat v_p<br>-5 90 92 94 96 98 100 500<br>450<br>-10 400<br>350<br>-15<br>300<br>-20 250<br>200<br>-25<br>150<br>-30 100<br>-35 50<br>0<br>-40 0 1 2 3 4<br><!-- End of picture text -->


### **MH370 path reconstruction based on polynomial interpolation of BTO and BFO derived data, v.1.5** 

Author, contact, date: Niels Tas, <u>niels44nl@gmail.com, 03/08/2019.</u> 

_This paper is a new version of the publication dated 4/6/19 (v. 0.16). The main change is the addition of “Case C” and extension of the results and discussion part accordingly._ 

### **1. Introduction** 

MH370 went missing in the night of March 7<sup>th</sup> to 8<sup>th</sup> 2014 with 239 souls onboard, following the official reports. Many attempts have been undertaken to reconstruct the flight path of the missing flight based on the recorded satcom meta-data, the so called BTO and BFO data. Most attempts are based on assuming certain navigational and speed control settings, typically after 19:41, and seeing which of the settings and initially assumed latitudes lead to the most acceptable fit to the BTO/BFO data, see for example [1, 2]. The assumption that will be followed and tested in this paper is that MH370 flew an arbitrary constant true track (CTT) path at an arbitrary constant flight level (FL), for at least the final two or three hours of the flight. Typically, in this timeframe MH370 was located near or south of Cocos Islands latitude. To reconstruct a flight path smooth low order polynomial fit to BTO as well as BFO derived data points after 19:41, were used as “input” functions. This interpolation procedure is consistent with the assumption that MH370 followed a near straight, or only slowly curving path, after 19:41. Based on these input functions different flight paths can be reconstructed, depending on the choice of the starting latitude and the assumed BFO bias frequency (FFB). The approach followed here is that a unique starting latitude is found for each assumed FFB by minimizing the variance of the track over a certain time interval towards the end of the flight. For each FFB a unique path is found with a certain speed profile connected to it. The speed profile found is then compared to long range cruise (LRC) control settings at the best fitting FL, and the path with the best fitting speed profile can then finally be considered as the “best fitting” path for these assumptions (arbitrary CTT,  LRC speed control, arbitrary FFB, and arbitrary fixed FL). Note that it is unclear at which stage of the flight MH370 entered this typical no-pilot input state. Based on initial findings which suggest that perhaps this state commenced after 21:00, the described approach is mainly applied to the final two – three hours of the flight. Initially, this approach and first results (indicating a near 180⁰ TT path for the final hours of the flight) were introduced on Victor Iannello’s blog in March 2019 [3]. The present document is a revision of the first full write-up shared hoping to stimulate discussion, and that possible errors or inaccuracies in the underlying analysis can be reported by critical readers. 

### **2. Approach and Models used** 

### _2.1 BTO and BFO based path reconstruction_ 

Based on interpolation to BTO [4] derived data points, a smooth function _r_ ( _t_ ) can be derived that represents the distance between the Inmarsat satellite and the aircraft at each moment in time after 19:41 (fig. 1a). Similarly, a function _D_ ( _t_ ) can be derived based on the BFO data [4], that represents the compensated Doppler shift of the L-band uplink frequency at each moment in time after 19:41 (fig. 1b). Based on these two functions it is possible to reconstruct a unique flight path for a given, assumed 19:41 latitude. This can be done in an analytical procedure for a spherical earth approximation [5]. Here, a numerical procedure was followed to take into account the more accurate spheroidal approximation of the earth shape. The aircraft is assumed to follow the surface of earth as described by WGS84 coordinates at a certain fixed geometrical altitude. A certain initial speed, bearing and latitude / longitude combination has to be given as initial condition. The path then develops in steps 


of typically 10 s. At each time step _r_ i and _D_ i are calculated [4, 6] and compared to the _r_ ( _t_ ) and _D_ ( _t_ ) input functions. A difference _r_ i – _r_ ( _t_ ) is used to change the bearing towards the next step. Similarly, a difference in _D_ i – _D_ ( _t_ ) is used to adjust the speed towards the next step. For both control actions a PDcontroller was implemented and optimized to reduce oscillatory output. The details of the equations used in the implementation are listed in appendix A. Calculations were carried out in Excel 2017 software on a rather standard laptop computer (i5, 8 GB) running Windows 10 operation system. 



<!-- Start of picture text -->
38000000<br>y = -9.0968095023E-08x³+7.4353866934E-03x²- 7,4653000777E+01x+<br>37800000 3.6942471680E+07<br>R2 = 9.9998948412E-01<br>37600000<br>37400000<br>37200000<br>37000000<br>36800000<br>36600000<br>r(t) 5000 15000 20000 25000<br>a)<br>D(t)<br>50<br>40 y =-1.71478194E-11x³ +8.87475363E-07x²-8.44430975E-03x-1.66440689E+01 R²=9.94390243E-01<br>30<br>20<br>-10 5000 10000 20000 25000<br>-20<br>-30<br>-40<br>-50<br><!-- End of picture text -->

|_t_|BTO|_r_(_t_)|
|---|---|---|
|[s]|[µs]|[m]|
|243|12480|36899264.61|
|4731|11500|36745559.43|
|8333|11740|36785969.95|
|11955|12780|36954746.02|
|15550|14540|37238631.3|
|20928|18040|37803701.87|
|21437|18400|37861991.19|



|_t_|_D_(_t_)|
|---|---|
|[s]|[Hz]|
|4731|-38|
|8333|-37|
|11955|-19|
|15550|5|
|17518|12|
|20928|39|



### _b)_ 

_Figure 1: a) Left: Graph showing the r(t) fitted function, and Right: table with the data points used, and b) Left: Graph showing the D(t) fitted function, and Right: table with the data points used._ 

### _2.2 Including atmospheric conditions (wind and temperature) and choosing flight level_ 

True Air Speed (TAS) can be calculated form ground velocity by proper vector addition of wind velocity components. Here the meteorological data conveniently shared by Dr. Bobby Ulich: “MH370 Weather Data – DrBobbyUlich – 2017.02.07” [7] has been used. TAS is calculated from ground speed at three points in time: 21:11, 22:41 and 00:11 UTC.  For 21:11 the 21:00 table is used. For 00:11 the 00:00 table, and for 22:41 an equally weighted average of the 21:00 and 00:00 value. In practice, at level flight and with A/P and A/T engaged, aircrafts are typically operated at a certain Mach number (M) or indicated airspeed  (IAS) setting, or in VNAV mode (LRC or ECON) may automatically follow a Mach/IAS curve based on altitude and weight. Variations in the wind along the flight path will then show up as variations in the ground speed. In the fit procedure followed in this paper, some of these variations may be “averaged out” when fitting the input functions. It was therefore decided to work with “smoothened” wind data in the conversion from ground speed to TAS. For the 21:11 wind data an equally weighted average of the wind at the 20:41, 21:11 and 21:41 position is composed. The 22:41 wind data is composed of the wind data at the 22:11, 22:41 and 23:11 positions, and the 00:11 wind data is based on the wind data at the 23:41 and 00:11 positions. The obtained “path based” TAS (TASp) 


is compared to the expected TAS (TASe) at the mentioned three points in time. Typically, the RMS difference between TASe and TASp is calculated for these three points, or for the final two points. Minimization the mean or RMS error is then used to find the optimal flight level for given path. TASe is calculated based on the LRC-Control table originating from the Flight Crew Operations Manual (FCOM) for the B777-200ER with RR Trent 892 engines. It gives LRC _M_ as a function of flight level and aircraft weight. The aircraft weight changes due to fuel flow are discussed below. A polynomial fit to the table was made (FL 310 – 390 and Weight 160 – 180 ton) to obtain a smooth 2D function to describe LRC _M_ . To convert _M_ into TAS, the speed of sound (in knots) was calculated through 38.968 SQRT(SAT) [8], where SAT is the static air temperature [K] on the specific flight level, moment, position; more details follow now. 

SAT is obtained at the 21:11, 22:41 and 00:11 positions using again the weather data tables for FL 340 [7]. The temperature difference  _T_ ISA with respect to ISA conditions is estimated by subtracting the ISA temperature for FL 340 (220.8 K) and by averaging over the three values. This  _T_ ISA is then used for fuel flow estimates. For _M_ to TAS conversion first the ISA _T_ is calculated for the specific flight level and compensated based on the  _T_ ISA,i for the specific moment / position. 

### _2.3 Modeling the change in weight due to fuel consumption_ 

To determine the (expected) LRC _M_ based on the LRC-Control table (originating from the Flight Crew Operations Manual (FCOM) for the B777-200ER with RR Trent 892 engines), it is necessary to know both FL and aircraft weight. For the aircraft weight at 00:11 it can be assumed that the it will be close to the zero fuel weight, i.e. 174.4 ton. The aircraft weight at 22:41 and 21:11 can be estimated by “backward” integration of the FF over time. This can be done quite easily if the flight level is assumed to be fixed. Based on the LRC-Control table, for a fixed FL between 310 and 390, the FF (in kg / hour for one engine) as a function of weight can be well approximated by a linear function _a_ ’ _x_ + _b_ ’. The coefficients a’ and b’ as a function of FL can described by a polynomial function. Effectively, FF is influenced by performance degradation which for 9M-MRO is estimated to result in around 1.5% higher FF, as well as by temperature effects (+3% FF per 10 degrees total air temperature (TAT)), [Victor Iannello, personal communication]. TAT is determined from the estimate for SAT (= TISA + TISA) by the relation TAT = SAT (1 + 0.2 M^2) [9]. For _M_ around 0.81 this means that typically TAT = 1.13 SAT. Based on these correction the effective FF function _ax_ + _b_ is established, with _x_ ranging from 1 for 160 ton to 3 for 200 ton. Using this expression the following differential equation for aircraft weight (in ton) vs. time (in hour) can be composed: 

d _W_ /d _t_ * = 2 _a_ ( _W_ – 140) / 20000 + 2 _b_ / 1000 = _c_ 1 _W_ + c2 

The solution to this DE with boundary condition that _W_ (0) = _W_ 0 = 174.4 ton and with time _t*_ in hours running back from 00:11, is given by: 

_W_ ( _t*_ ) = _h_ e<sup>_c_1</sup><sup>_t*_</sup> – _c_ 2 / _c_ 1, with _h_ = _W_ 0 + _c_ 2 / _c_ 1 

Based on this expression, it is possible to calculate TASe for 00:11, 22:41 and 21:11 for an arbitrary chosen fixed FL between 310 and 390. 


### _2.4 LRC, True Track path reconstruction and characterization procedure_ 

The first step for each path reconstruction calculation is to choose _D_ 0 and then to (manually) vary 0 and 0 to fulfil _r_ ( _t_ ) ≈ _rc_ ( _t_ ) at the starting position, and minimize path curvature over the 19:41 – 00:19 interval by minimizing the variance of the track. Figs. 2a, b show a typical result for _D_ 0 = 0 Hz. In Figs. 2c, d one can see the path curvature is very sensitive for a small change in the initial latitude. The optimal initial latitude and longitude, 0 and 0 is therefore chosen with a 0.01 degree precision. The choice for initial ground speed and track, _vp_ 0 and 0, is less critical and can easily be optimized in one iteration. As one can see, following this procedure, the initial path reproduction result for _D_ 0 = 0 Hz suggests that possibly some maneuvering was still ongoing before roughly 21:41 UTC, as both there is significant path curvature as well as an significant increasing trend in the ground speed (GS). Based on fuel being consumed a decreasing trend at least in the TAS would be expected. The increase in GS cannot be reconciled with a decrease in TAS by including the effect of wind. Note, however, that a different fitting to the _D_ i and _r_ i data points (still within acceptable error margin) could possibly lead to a different “characterization” of the 19:41 – 21:41  interval. Another possible explanation for the unexpected trend in the calculated speed over the four and half hours interval is the limited validity of the “zeroth order” approximation for the bias frequency shift. Given this slightly unexpected initial result it was decided to perform three series of simulations, one based on minimizing the variance in track for the 19:41 – 00:19 interval (Case A), one based on “straightening” the 22:11 – 00:19 interval (Case B) , and one based on “straightening” the 21:11 – 00:19 interval (Case C). The analysis of the resulting speed profile has been limited to the final three hours of the flight. More in detail, the three cases that were considered: 

_Case A:_ minimize var(track[19:41 – 00:19]), choose FL to minimize RMS3(TASp – TASe), choose path with minimal RMS3 value. 

RMS3(TAS) based on 21:11, 22:41, 00:11 data points. 

This case was designed to check if CTT, LRC could be applied to the whole 19:41 – 00:19 interval. 

_Case B:_ minimize var(track[22:11 – 00:19]), choose FL to minimize RMS2(TASp – TASe), choose path with minimal RMS2 value. 

RMS2(TAS) based on 22:41 and 00:11 data points. 

This case was designed to check if CTT, LRC could be applied to the final third of the 19:41 – 00:19 interval. 

_Case C:_ minimize var(track[21:11 – 00:19]), choose FL to minimize mean3(TASp – TASe), choose path with minimal RMS3 value. 

mean3(TAS) based on 21:11, 22:41, 00:11 data points. 

This case was designed to check if CTT, LRC could be applied to the final two third of the 19:41 – 00:19 interval. 

In all cases a geometrical altitude of 11 km was used in the BTO related calculations. The results of all cases will be presented in the next section. 




<!-- Start of picture text -->
Path lon, lat<br>-5 90 92 94 96 98 100<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br>-40<br>a)  Path for  D o = 0 Hz, (19:41) =  N0.75⁰<br>Path lon, lat<br>-5 90 92 94 96 98 100<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br>-40<br><!-- End of picture text -->

_c)_ Path for _D_ o = 0 Hz, (19:41) =  N1.25⁰ 



<!-- Start of picture text -->
v_p<br>-500<br>-450<br>-400<br>350<br>300<br>250<br>200<br>150<br>100<br>50<br>0.5 1.5 2.5 3.5 4.5<br><!-- End of picture text -->

_b)_ Speed profile for _D_ o = 0 Hz, (19:41) =  N0.75⁰. Time in hours after 19:41 UTC and GS in knots. 



<!-- Start of picture text -->
Path lon, lat<br>-5 90 92 94 96 98 100<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br>-40<br><!-- End of picture text -->



<!-- Start of picture text -->
d)  Path for  D o = 0 Hz, (19:41) =  N0.25⁰<br><!-- End of picture text -->

_Figure 2: a) and b) Typical result of minimization of path curvature; c) and d) Illustrating the effect of a small variation in the initial latitude (± 0.5⁰)._ 

### **3. Summary of Results** 

### _3.1 Case A_ 

_Table 3: Key calculation results for case A_ 

|**Do**|**1941**<br>**Lat**|**0019**<br>**Lat**|**Var**<br>**Track**<br>**1941**<br>**0019**|**Var**<br>**Track**<br>**2111**<br>**0019**|**Av**<br>**track**<br>**2111**<br>**0019**|**FL**|**RMS3**<br>**TAS**|**TASp**<br>**0011**|**TASe**<br>**0011**|**TASp**<br>**2241**|**TASe**<br>**2241**|**TASp**<br>**2111**|**TASe**<br>**2111**|**T, M**<br>**0011**<br>**[K],**|**T, M**<br>**2241**<br>**[K],**|**T, M**<br>**2111**<br>**[K],**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**[Hz]**|**[deg]**|**[deg]**|**[deg**<sup>**2**</sup>**]**|**[deg**<sup>**2**</sup>**]**|**[deg]**|**[hft]**|**[kt]**|**[kt]**|**[kt]**|**[kt]**|**[kt]**|**[kt]**|**[kt]**|**[-]**|**[-]**|**[-]**|
|0|0.75|-35.06|2.18|0.473|181.4|346|12.17|467.7|453.7|469.2|470.2|464.1|479.8|221.9<br>0.782|230.0<br>0.796|231.5<br>0.809|
|-1|1.77|-34.35|1.78|0.392|180.0|345|6.91|462.2|454.8|470.5|469.6|469.8|479.1|223.8<br>0.780|230.2<br>0.794|231.6<br>0.808|
|-2|2.80|-33.60|1.36|0.270|178.6|346|3.87|460.1|455.5|471.0|470.5|474.9|479.8|223.7<br>0.782|230.3<br>0.796|231.5<br>0.809|
|-3|3.83|-32.85|0.967|0.196|176.9|348|0.85|460.0|458.1|473.4|472.3|481.7|481.2|224.6<br>0.784|230.4<br>0.798|231.3<br>0.812|
|-4|4.87|-32.07|0.617|0.113|176.0|353|3.72|457.4|461.9|476.6|475.2|487.5|483.1|224.2<br>0.792|229.4<br>0.805|229.7<br>0.818|
|-5|5.91|-31.31|0.325|0.069|174.7|356|7.75|455.7|464.5|479.3|477.0|494.3|484.5|224.4<br>0.796|228.9<br>0.809|229.1<br>0.821|
|-6|6.98|-30.50|0.113|0.016|173.4|356|14.27|449.4|466.2|481.4|477.5|502.4|484.7|226.0<br>0.796|229.4<br>0.809|229.2<br>0.821|



The flight path giving the smallest RMS3(TAS) as indicated in green, is for _D_ o = -3 Hz, and for LRC speed control at FL348, corresponding with an average 177.3 degrees TT for the final  four and half hours of the flight. The corresponding path and GS profile are plotted in fig. 3. 




<!-- Start of picture text -->
10<br>5 Path lon, lat v_p<br>0 600<br>-5 90 92 96 98 100 500<br>-10 400<br>-15<br>300<br>-20<br>-25 200<br>-30 100<br>-35<br>-40 0.5 1.5 2.5 3.5 4.5<br><!-- End of picture text -->

_Figure 3: Path (left) and ground speed (right) for Do = -3 Hz,_  _(19:41) =  N3.83⁰. Time in hours after 19:41 UTC and GS in knots._ 

### _3.2 Case B_ 

_Table 4: Key calculation results for case B_ 

|**Do**<br>**[Hz]**|**1941**<br>**Lat**<br>**[deg]**|**0019**<br>**Lat**<br>**[deg]**|**Var**<br>**Track**<br>**22:11**<br>**00:19**<br>**[deg**<sup>**2**</sup>**]**|**Av**<br>**track**<br>**22:11**<br>**00:19**<br>**[deg]**|**FL**<br>**[hft]**|**RMS2**<br>**TAS**<br>**[kt]**|**TASp**<br>**0011**<br>**[kt]**|**TASe**<br>**0011**<br>**[kt]**|**TASp**<br>**2241**<br>**[kt]**|**TASe**<br>**2241**<br>**[kt]**|**T**<br>**0011**<br>**[K]**|**M**<br>**0011**<br>**[-]**|**T**<br>**2241**<br>**[K]**|**M**<br>**2241**<br>**[-]**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|-3|3.89|-32.59|0.001|176.3|338|5.75|445.6|451.6|471.4|465.9|226.6|0.770|232.4|0.784|
|-2|2.87|-33.30|0.004|177.4|335|4.91|444.8|449.6|468.4|463.5|227.2|0.766|232.5|0.780|
|-1|1.85|-34.01|0.013|178.6|337|4.80|444.7|449.6|469.3|464.8|225.4|0.768|232.1|0.783|
|0|0.83|-34.75|0.029|180.0|341|0.87|451.6|450.4|466.5|467.0|222.9|0.774|230.9|0.789|
|1|-0.18|-35.46|0.055|181.3|343|1.25|452.8|451.8|466.5|468.0|222.6|0.777|230.2|0.791|
|2|-1.19|-36.16|0.097|182.7|344|2.00|453.5|451.5|466.7|468.6|221.4|0.779|230.0|0.793|
|3|-2.19|-36.85|0.163|184.2|342|2.10|451.8|449.8|465.3|467.5|221.4|0.775|230.6|0.790|



The flight path giving the smallest RMS2(TAS) as indicated in green, is for _D_ o = 0 Hz, corresponding with an average 180.0 degrees TT for the final  two hours of the flight, for LRC speed control at FL341. The corresponding path and GS profile are plotted in fig. 4. 



<!-- Start of picture text -->
0 Path lon, lat 500 v_p<br>90 92 94 96 98 100<br>-5 450<br>400<br>-10<br>350<br>-15 300<br>20 250<br>200<br>150<br>100<br>25 30 3 50<br>-40 0.5 1.5 2.5 3.5 4.5<br><!-- End of picture text -->

_Figure 4: Path (left) and ground speed (right) for Do = 0 Hz,_  _(19:41) = N0.83⁰. Time in hours after 19:41 UTC and GS in knots._ 


### _3.3 Case C_ 

_Table 5: Key calculation results for case C_ 

|**Do**<br>**[Hz]**|**1941**<br>**Lat**<br>**[deg]**|**0019**<br>**Lat**<br>**[deg]**|**Var**<br>**Track**<br>**21:11**<br>**00:19**<br>**[deg**<sup>**2**</sup>**]**|**Av**<br>**track**<br>**21:11**<br>**00:19**<br>**[deg]**|**FL**<br>**[hft]**|**RMS3**<br>**TAS**<br>**[kt]**|**TASp**<br>**0011**<br>**[kt]**|**TASe**<br>**0011**<br>**[kt]**|**TASp**<br>**2241**<br>**[kt]**|**TASe**<br>**2241**<br>**[kt]**|**TASp**<br>**2111**<br>**[kt]**|**TASe**<br>**2111**<br>**[kt]**|**T, M**<br>**0011**<br>**[K],**<br>**[-]**|**T, M**<br>**2241**<br>**[K],**<br>**[-]**|**T, M**<br>**2111**<br>**[K],**<br>**[-]**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|0|0.83|-34.75|0.031|180.0|335|6.06|451.6|446.5|466.5|463.1|464.4|473.0|224.1<br>0.766|232.1<br>0.780|233.5<br>0.794|
|-0.5|1.33|-34.40|0.024|179.4|335.6|4.66|450.7|448.6|467.8|463.5|466.9|473.4|225.7<br>0.766|232.1<br>0.781|233.4<br>0.795|
|-1|1.84|-34.05|0.020|178.8|335.3|4.45|446.9|448.4|469.7|463.5|468.8|473.3|225.7<br>0.766|232.4<br>0.780|233.5<br>0.795|
|-1.5|2.36|-33.67|0.015|178.1|335.3|3.08|446.0|448.5|467.9|463.7|471.6|473.4|225.8<br>0.766|232.4<br>0.780|233.6<br>0.795|
|-2|2.86|-33.34|0.013|177.6|336.6|3.57|446.2|450.7|468.8|464.5|474.4|474.3|226.9<br>0.768|232.2<br>0.782|233.4<br>0.797|
|-2.5|3.37|-32.98|0.010|177.0|339.7|3.92|447.2|452.7|470.5|467.1|478.3|476.4|226.2<br>0.772|232.0<br>0.787|232.9<br>0.801|
|-3|3.89|-32.59|0.008|176.4|341|5,49|445.7|453.6|471.4|467.9|481.2|477.2|226.0<br>0.774|231.8<br>0.789|232.7<br>0.803|



For each value of _D_ 0, the FL giving a minimum (near zero) mean3(TAS) was selected. The flight path giving the smallest RMS3(TAS) as indicated in green, is for _D_ o = -1.5 Hz, corresponding with an average 178.1 degrees TT for the final  3 hours of the flight, for LRC speed control at FL335. The corresponding path and GS profile are plotted in fig. 5. 



<!-- Start of picture text -->
Path lon, lat v_p<br>600<br>90 92 94 96 86 100<br>5 500<br>-10<br>400<br>300<br>200<br>5 20 25 30 35 100<br>-40 0<br>0,5 1,5 2,5 3,5 4,5<br><!-- End of picture text -->

_Figure 5: Path (left) and ground speed (right) for Do = -1.5 Hz,_  _(19:41) = N2.36⁰. Time in hours after 19:41 UTC and GS in knots_ 

### **4. Discussion, conclusions and recommendations** 

In summary, based on interpolation of BTO and BFO derived data points, flight path estimates including ground speed curves have been obtained. In these calculations, two free parameters impact the result: possible offset in the FFB (assumed to be constant after 19:41) and the initial latitude. The offset in FFB was systematically varied and for each value a starting latitude was chosen that minimizes the path curvature for the final hours of the flight (CTT assumption). The ground speed was converted in TAS at fixed moments between 19:41 and 00:19 and the path derived TAS compared to the expected TAS for LRC speed setting. FL was estimated by minimizing the difference between path derived TAS and expected TAS based on estimated weight (changes) in relation to fuel consumption. For all three cases considered a FL is found that is close to typical B777 cruise conditions (FL340 – 350). This gives some confidence in the validity of the CTT / LRC assumption. 


When looking at figs. 3 – 5 it is clear that the results of the followed “best fit” approach suggest that some maneuvering  was still taking place after 19:41. Looking at the calculated track, the results suggest that MH370 was not flying on a constant heading or bearing setting until around 21:00 UTC. Looking at the speed profiles, cases A and C suggest that FL and/or auto-throttle settings were changing up to about 21:00 UTC as well, while case B suggests that auto-throttle and/or FL settings were fixed at an even later moment time. 

Case A shows a good fit with LRC speed control at constant FL after 21:11. However, the strategy to minimize the variation in the track angle over the whole 19:41 to 00:19 interval results in a relative large value for the variance of the track, even if we leave the first 1.5 hours out. As a consequence, case A seems to perform poor in a “backward” fit to the BTO/BFO data, as kindly performed by Richard Godfrey. 

In Case B, the strategy to minimize variance in the track angle only after 22:11 results indeed in a much lower value for the variance compared to Case A. Compatibility with LRC speed control at constant FL was optimized and confirmed for 22:41 onwards. A near constant true track, however, is indicated from a  significantly earlier moment onwards (typically after around 21:00). The “optimum” in the obtained results for case _B_ gives a clue that MH370 was perhaps flying straight south in the final few hours of the flight, at standard cruise conditions (LRC control and FL340 – FL350). The connected area of interest is indicated by a latitude of 34.75 degrees south at 00:19:29 UTC. A path following a track near 180⁰ was previously indicated by Inmarsat [4] and Victor Iannello [10] as candidate path consistent with the BTO/BFO data. 

In Case C, like in case B, the strategy to minimize variance in the track angle only after 21:11 results in a relative low value for the variance as well. Compatibility with LRC speed control at constant FL was optimized for 21:11 onwards, and although the RMS value of the error in path derived versus expected TAS is a bit higher than for case B, this case performs well in a “backward” check again kindly provided by Richard Godfrey. The “optimum” for Case C suggests a TT close to 178 degrees (and FL 335). The track passes closely along waypoint BEBIM at around 21:21, going in the direction of waypoint EKUTA (as noticed by @Ventus45). 

It is important to note that the found link between the TT paths and the standard cruise conditions for all these cases could be coincidental: we cannot be sure that MH370 was operated in a CTT navigational mode at LRC speed control. Other combinations of navigational and speed control modes may provide a good fit to the BTO/BFO data as well. In addition, at 180 degrees (true) track navigation by waypoint (great circle path) cannot be distinguished from CTT navigation. Note also that there are approximations made in the incorporation of wind data which may impact the parameters of the found optimal paths. Different input functions _D_ ( _t_ ) and _r_ ( _t_ ) may give a shift in the 00:19 position, track and FL for the optimal paths. Therefore, to get a more complete picture of the statistically “allowed” flight paths and their probability, a more extensive study is needed. Based on the current approach, a systematic variation of the input function _D_ ( _t_ ) and _r_ ( _t_ ) and the connected variation in the optimal flight path parameters (track, FL, bias frequency / starting latitude) could be analyzed. 

Alternatively, the “inverse” procedure (systematic variation of flight path parameters and analyzing the resulting fit to the BTO and BFO data) can be followed. In a recent publication, Richard Godfrey et al. [11] summarized their effort to select a limited number of candidate flight paths from several hundred trial paths using this approach. The preliminary conclusion is that there remains one candidate flight path from the several hundred considered, under the assumption that no maneuvering happened after 19:41. This candidate flight path is LRC, LNAV 180 degrees, FL 390. It runs parallel to the “optimal Case B” path, some tens of kilometers to the east. 


The procedure presented and paths found in the current paper could be helpful to complete the flight path parameter space to be studied for the “inverse” approach. An important aspect of the “best fit” procedure presented here is the focus it puts on those flight paths that lead to a (near) zero mean BTO error. 

A search recommendation should be formulated with a holistic look at all available data and information (including oceanic drift models of recovered debris and end-of-flight analysis) . Based on the current results and other information available in the public domain, the author would suggest parties planning new deep sea search activities to keep considering the area indicated in the conclusions of the “First Principles Review” meeting [12] as area of high interest, i.e. the area defined by the latitude range of approximately S33 – S36 degrees, near the 7<sup>th</sup> arc. 

### **5. References** 

- [1] Victor Iannello, <u>http://mh370.radiantphysics.com/2017/10/22/possible-mh370-paths-alonggreat-circles/</u> 

- [2]  Bobby Ulich, “Identification of MH370 Route into the Southern Indian Ocean”, 07/03/2018, <u>https://drive.google.com/file/d/1NM7c9Vs6dJgOczqnU0682Jqw5Mjp84-J/view</u> 

- [3] <u>http://mh370.radiantphysics.com/2019/03/03/mh370-family-member-give-us-thetruth/#comment-22264</u> and <u>http://mh370.radiantphysics.com/2019/03/03/mh370-familymember-give-us-the-truth/#comment-22323</u> 

- [4] Chris Ashton et al., “The Search for MH370”, The Journal of Navigation (2015), 68,1 –22. 

- [5] Niels Tas, “Straight path solutions derived from the MH370 “Inmarsat” data (v0.9)”, 10/10/2017, <u>https://www.dropbox.com/s/0vt9unc8y0znwj3/Straight%20path_V0_9.pdf?dl=0</u> 

- [6] Henrik Rydberg, “MH370: Finding the Path”, June 3 2014. <u>http://bitmath.org/mh370/mh370path.pdf</u> 

- [7]  Bobby Ulich, “MH370 Weather Data” (07/02/2017), <u>https://drive.google.com/file/d/0BzOIIFNlx2aUcEY5YkJtY0lpckE/view</u> 

- [8] William Gracey, “Measurement of Aircraft Speed and Altitude”, NASA Reference Publication 1046 (1980), p. 18. 

- [9] <u>https://en.wikipedia.org/wiki/Total_air_temperature</u> 

- [10] Victor Iannello, “MH370 Scenario with a Landing At Banda Aceh, by Victor Iannello”, (2014), <u>https://www.dropbox.com/s/bs8i0w6ux79ai9o/2014-0823%20MH370%20Landing%20at%20Banda%20Aceh.pdf?dl=0</u> 

- [11] Richard Godfrey, Bobby Ulich, Victor Iannello, “Blowin’ in the Wind, Scanning the Southern Indian Ocean for MH370”, (24 June 2019), <u>https://www.dropbox.com/s/9rpcnslz9g4izet/201906-30%20Blowing%20in%20the%20Wind%20-</u> 

   - <u>%20Scanning%20the%20Southern%20Indian%20Ocean%20for%20MH370.pdf?dl=0</u> 

- [12] ATSB Transport Safety Report (20 December 2016)  “MH370 – First Principles Review”, <u>https://www.atsb.gov.au/media/5772107/ae2014054_final-first-principles-report.pdf</u> 


_The previous version (0.16) of this publication can be downloaded through the following link:_ 

<u>https://www.dropbox.com/s/aji9c4uug7m1jm1/MH370%20path%20reconstruction_polynomial_WG S84_LRC_TT report_v0_16.pdf?dl=0</u> 

**Acknowledgements:** The author would like to thank Dr. Victor Iannello for sharing his insights in fuel consumption modeling, and for suggesting an important textual improvement. Richard Godfrey, BSc, kindly offered evaluation of the paths found through cases A and C. 


### **Appendix A: Essential constants, variables and expressions used for MH370 path reconstruction based on a** **_D_ (** **_t_ ) and** **_r_ (** **_t_ ) input functions** 

Author, contact, date: Niels Tas, <u>niels44nl@gmail.com, 05/04/2019.</u> 

### **Definition of constants** 

|_D_o|offset in compensated Doppler shift_D_[Hz]|
|---|---|
|0|initial latitude [degrees]|
|0|initial longitude [degrees]|
|_h_|height [m]|
|_t_|time step [s], standard 10 s|
|_a_|equatorial radius earth [6378.137 km]|
|1/_fl_|reciprocal flattening [298.257223563]|
|_b_|polar radius earth [6356.752 km],_b_=_a_(1 –_fl_)|
|_e_|eccentricity of ellipsoid [0.08181919],_e_<sup>2</sup>= 1 –_b_<sup>2</sup>/_a_<sup>2</sup>|
|c|speed of light [299792458 m/s]|
|_f_|L-band uplink frequency [1646652.500 kHz]|
|0|initial track [degrees]|
|vp0|initial ground speed [m/s]|
|_vcp_|proportional control constant for ground speed [typically -5 m]|
|_tcp_|proportional control constant for track [typically -0.0000002 rad / m]|
|_tcd_|differential control constant for track [typically -0.0001 rads / m]|
|**Varia**|**bles and expressions used:**<br>   <br><br>|
|_t_i|time at step_i_[s] (after 18:22:12 UTC)<br>_t_i=_t_i-1+_t_<br>(1)|
|_T_i|time at step_i_[s] (after 00:00:00 UTC)<br>_T_i=_T_i-1+_t_<br>(2)|
|_r_i|measured / interpolated distance ac – sat at step_i_[m]|
||_r_i= -0.000000090968095023*_t_i<sup>3</sup>+ 0.0074353866934*_t_i<sup>2</sup>-74.653000777*_t_i+ 36942471.68<br>(3a)<br>Based on measured BTOs, (_xp_,_yp_,_zp_) “Perth” location (-2368800, 4881100, -3342000),|
||_sx_i,_sy_i,_sz_ifunctions, and relation_r = c_(BTOµs+ 495679)10<sup>-6</sup>/2 – sqrt((sx – xp)<sup>2</sup>+ (sy – yp)<sup>2</sup>+|
||(sz – zp)<sup>2</sup>)|
||(3b)|
|_D_i|measured / interpolated compensated Doppler at step_i_[Hz]|




||_D_i= -0.0000000000171478194*_t_i<sup>3</sup>+ 0.000000887475363*_t_i<sup>2</sup>– 0.00844430975*_t_i-||
|---|---|---|
||16.6440689 +_D_0|(4)|
|_sx_i|satellite_x_-position at step_i_[m]||
||-7.156303788067E-14*_T_i<sup>4</sup>+ 2.093752961033E-08*_T_i<sup>3</sup>- 0.002281364082322*_T_i<sup>2</sup>+<br>111.684564285*_T_i+ 16040959.2748|(5)|
|_sy_i|satellite_y_-position at step_i_[m]||
||-7.670076693834E-14*_T_i<sup>4</sup>+ 2.146948402118E-08*_T_i<sup>3</sup>- 0.002229162494695*_T_i<sup>2</sup>+<br>100.7327729417*_T_i+ 36416999.6659|(6)|
|_sz_i|satellite_z_-position at step i [m]||
||1.322480646983E-12*_T_i<sup>4</sup>- 0.0000003733950626101*_T_i<sup>3</sup>+ 0.03634007195109*_T_i<sup>2</sup>-<br>1409.506469614*_T_i+ 18126134.48133|(7)|
|_vsx_i|satellite_x_-velocity at step_i_[m / s]<br>3.659518863072E-22*_T_i<sup>5</sup>- 1.437595860998E-16*_T_i<sup>4</sup>+ 2.212532727107E-11*_T_i<sup>3</sup>-<br>0.000001670824439029*_T_i<sup>2</sup>+ 0.0619948030967*_T_i- 903.0974711996<br>(8)||
|_vsy_i|satellite_y_-velocity at step_i_[m / s]||
||3.798294495536E-22*_T_i<sup>5</sup>- 1.270295859041E-16*_T_i<sup>4</sup>+ 1.647909127305E-11*_T_i<sup>3</sup>-<br>0.000001029486991346*_T_i<sup>2</sup>+ 0.03062921659136*_T_i- 341.2549605906<br>(9)||
|_vsz_i|satellite_z_-velocity at step_i_[m / s]||
||-1.399512401174E-21*_T_i<sup>5</sup>+ 4.941274891645E-16*_T_i<sup>4</sup>- 6.414218417304E-11*_T_i<sup>3</sup>+<br>0.000003733085675541*_T_i<sup>2</sup>- 0.09607183225937*_T_i+ 925.479844246|(10)|
|_px_i|aircraft position_x_[m]||
||_px_i= cos(i)cos(i)(_a_/ sqrt(1 –_e_<sup>2</sup>sin<sup>2</sup>(i)) +_h_i)|(11)|
|_py_i|aircraft position_y_[m]||
||_py_i= cos(i)sin(i)(_a_/ sqrt(1 –_e_<sup>2</sup>sin<sup>2</sup>(i)) +_h_i)|(12)|
|_pz_i|aircraft position_z_[m]||
||_pz_i= sin(i)((_b_<sup>2</sup>/_a_<sup>2</sup>) _a_/ sqrt(1 –_e_<sup>2</sup>sin<sup>2</sup>(i)) +_h_i)|(13)|
|_vpx_i|aircraft velocity_x_-component at step_i_[m / s]||
||_vpx_i= -_vp_isin(i)sin(i) -_vp_icos(i)sin(i)cos(i)|(14)|
|_vpy_i|aircraft velocity_y_-component at step_i_[m / s]||
||_vpy_i=_vp_isin(i)cos(i) -_vp_icos(i)sin(i)cos(i)|(15)|
|_vpz_i|aircraft velocity_z_-component at step_i_[m / s]||
||_vpz_i=_vp_icos(i)cos(i)|(16)|




|_p_i|distance ac to nominal sat position [m] at step_i_||
|---|---|---|
||_p_= sqrt((_px_i– 18334000)<sup>2</sup>+ (_py_i– 38438000)<sup>2</sup>+_pz_i<sup>2</sup>)|(17)|
|I|latitude at step_i_[rad]||
||i=i-1+ (_vn_i-1/ (_a_(1 –_e_<sup>2</sup>) / (1 –_e_<sup>2</sup>sin<sup>2</sup>i-1)<sup>3/2</sup>+_h_i-1))_t_|(18)|
|I|longitude at step_i_[rad]||
||i=i-1+ (_ve_i-1/ cos(i-1) / (_a_/ (1 –_e_<sup>2</sup>sin<sup>2</sup>i-1)<sup>1/2</sup>+_h_i-1))_t_<br>(19)||
|_vn_i|aircraft velocity north component at step_i_[m /s]<br>_vn_i=_vp_icos(i)|(20)|
|_ve_I|aircraft velocity east component at step_i_[m /s]<br>_vn_i=_vp_isin(i)|(21)|
|_vu_i|aircraft velocity up component at step_i_[m /s]<br>_vu_i= 0|(22)|
|_vp_i|ground speed at step_i_[m / s]<br>_vp_i=_vp_i-1+_vcp_(_D_i-1–_D2_i-1)|(23)|
|I|track at step_i_[rad]<br>i=i-1+_tcp_  _er_i-1+_tcd_  _der_i-1|(24)|
|_h_i|height at step_i_[m]<br>_h_i=_h_i-1+_dh_I|(25)|
|_dh_i|change in height at step_i_[typically 0 m]||
|_rc_i|calculated ac – sat distance at step_i_[m]||
||_rc_i= sqrt((_sx_i–_px_i)<sup>2</sup>+ (_sy_i–_py_i)<sup>2</sup>+ (_sz_i–_pz_i)<sup>2</sup>)|(26)|
|_D1_i|First order approximation of compensated Doppler shift at step_i_[Hz]||
||_D1_i= (_f_/ (_c_∙_p_i))(_vsx_i(_px_i - 18334000) +_vsy_i(_py_i-38438000) +_vsz_i∙_pz_i+||
||(_sx_i-18334000)(_vpx_i -_vsx_i) + (_sy_i - 38438000)(_vpy_i-_vsy_i) +_sz_i(_vpz_i-_vsz_i))|(27)|
|_D2_i|Second order approximation of compensated Doppler shift at step_i_[Hz]||
||_D2_i=_D1_i- (_f_/ (_c_∙_p_i<sup>3</sup>))((_sx_i– 18334000)∙(_px_i– 18334000) + (_sy_i– 38438000)∙(_py_i– 38438|000)|
||+_sz_i∙_pz_i– (_sx_i– 18334000)<sup>2</sup>/ 2 + (_sy_i– 38438000)<sup>2</sup>/ 2 +_sz_i<sup>2</sup>/ 2)∙((_px_i– 18334000)∙_vpx_i<sup>2</sup>|+|
||(_py_i– 38438000)∙_vpy_i+_pz_i∙_vpz_i)|(28)|
|_er_i|difference calculated and measured ac – sat distance at step_i_||
||_er_i=_r_i–_rc_i|(29)|
|_der_i|time derivative of_er_i<br>_der_i= (_er_i–_er_i-1) /_t_|(30)|




### **MH370 path reconstruction by combining a “LRC” speed profile with the “BTO” data, v. 0.9** 

Author, email: Niels Tas, niels44nl@gmail.com 

### Date: October 27<sup>th</sup> 2019 **.** 

_This is a first short note to introduce a new approach for MH370 path reconstruction and to share the key initial results in an early stage. A more extensive paper will follow. This note and other key papers can be downloaded from “science4u.org”. Questions, remarks and suggestions for improvement can be addressed to the author by email._ 

### **1. Introduction** 

In a short note [1] I showed the mathematical possibility to reconstruct the MH370 flight path (at least for the final four and half hours of the flight) based on available BTO and BFO data, assuming that the data indeed has been generated by MH370, that it made no or only slight turns, and was in level flight. A BTO and BFO value is obtained for each moment in time by polynomial interpolation of the measured (scarce) data. Following this methodology, the first major problem in limiting the range of possible solutions is caused by the uncertainty about the accuracy of the BFO data, in particular related to the unknown reference oscillator drift. To account for this effect I typically introduced an arbitrary offset to the BFO polynomial. The second major problem is the unknown initial position for the numerical vector integration procedure. In [1] an extra assumption was introduced: MH370 followed a constant true track (CTT), which resulted in a mathematical boundary condition that the path curvature should be minimized, hence fixing the unknown initial position. 

In a follow-up study [2] the accuracy was enhanced by accounting for the non-spherical shape of the earth (WGS84 coordinates were implemented) and an effort was made to further limit the range of possible solutions by introducing the extra assumption that LRC speed control was employed in the final hours of the flight. Through this extra assumption it was possible to also fix the arbitrary offset to the BFO polynomial [2]. Two “best fit” paths were found (depending on the time interval for which the path curvature was minimized), one indicating a 00:19 latitude of round 34.8 degrees south and the other indicating around 33.7 degrees south. One of the weak points of this approach is the assumption of a constant offset in the BFO polynomial to account for the oscillator drift, hence perhaps the imperfect fit to the LRC speed profile. In an effort to circumvent this issue, I propose to reconstruct possible flight paths by combining the BTO polynomial (to be used to adjust the local track at each time step) with a LRC speed profile (used to estimate the _GS_ at each time step). The problem with this approach is that a new unknown is introduced: the flight level ( _FL_ ), needed to determine the _GS_ . Therefore, “least curvature” paths were reconstructed for a range of _FL_ s and the one giving the overall lowest curvature is considered as “best fit” solution. 

### **2. Methodology** 

The same vector integration method as in ref. [2] (see appendix A) was employed, with one main difference: the LRC speed profile ( _TAS_ ) is used as a “target” function to increase or decrease the ground speed in each time step. Again a step size of 10s was used. Meteorological data (wind and temperature) from the nearest pressure level and nearest point in time (3 hours interval), within one degree latitude and longitude position accuracy was read out from a table containing the data for the night of 7<sup>th</sup> to 8<sup>th</sup> 


March 2014 [3]. Using this data, the known LRC Mach number as a function of weight ( _W_ ) and _FL_ could be transferred into true airspeed ( _TAS_ ) and then into ground speed ( _GS_ ). As the speed of sound is a direct function of the local temperature, the temperature for intermediate _FL_ s is estimated by adjusting the temperature for the nearest pressure level by -2 K per 1000 feet. Deviation from ISA temperature ( _T_ ISA), which is relevant for the fuel flow ( _FF_ ) estimate, was estimated at the nearest pressure level. The _FF_ ( as a function of _FL_ , _W_ and  _T_ ISA), and corrected for an assumed performance degradation factor of 1.5%, was used in each time step to reduce the aircraft weight. The initial fuel amount was chosen such that at 00:17:30 all fuel is consumed (total remaining weight 174.4 ton). The 2D functions describing _FF_ and _M_ as a function of _FL_ and _W_ (based on the manufacturer table) have been improved with respect to those used in [2] to further increase the accuracy of the calculations. Geometrical altitude of the nearest pressure level was used to estimate deviation from ISA conditions, and this was used to translate _FL_ into local geometrical aircraft altitude. 

By comparing _TAS_ and _GS_ for a typical flight path with those calculated and kindly shared by Richard Godfrey, BSc, it was found that the (4.5 hours) average _TAS_ would differ around 0.6 parts per thousand and the _GS_ around 2 parts per thousand. This corresponds to  distance of around 1 nm per hour flight time. There is, however, a significant difference in the distance traveled based on the latitudes, longitudes found between the two tools: around 15 nm. I therefore checked the great circle distance between the 20:41 and 00:11 positions for a typical generated path and compared it with 3.5 x the average _GS_ for 20:41 – 00:11. There is a match within 1 nm when properly taking the geometrical flight altitude into account. 

### **3. Key Results** 

_Table 1: Key calculation results for FLs in the range from 310 to 390_ 

|**_FL_**<br>**[hft]**|**19:41**<br>**_Lat,_**<br>**_Lon_**<br>**[deg]**|**20:41**<br>**_Lat,_**<br>**_Lon_**<br>**[deg]**|**00:19**<br>**_Lat,_**<br>**_Lon_**<br>**[deg]**|**Av**<br>**_Track_**<br>**20:41**<br>**00:11**<br>**[deg]**|**Var**<br>**_Track_**<br>**20:41**<br>**00:11**<br>**[deg**<sup>**2**</sup>**]**|**20:41**<br>**_M_**<br>**[-]**|**00:11**<br>**_M_**<br>**[-]**|**20:41**<br>**_TAS_**<br>**[kts]**|**00:11**<br>**_TAS_**<br>**[kts]**|
|---|---|---|---|---|---|---|---|---|---|
|310|3.37,<br>93.69|-4.53,<br>93.74|-32.16,<br>96.20|175.2|1.27|0.766|0.732|462.6|436.5|
|330|2.92,<br>93.71|-5.07,<br>93.64|-33.23,<br>95.07|177.3|0.49|0.793|0.760|473.1|447.1|
|350|2.45,<br>93.74|-5.74,<br>93.50|-34.54,<br>93.52|180.0|0.18|0.820|0.788|484.7|458.3|
|370|2.54,<br>93.74|-5.64,<br>93.54|-34.73,<br>93.30|180.4|0.63|0.837|0.815|487.2|475.6|
|390|2.62,<br>93.75|-5.51,<br>93.57|-34.82,<br>93.19|180.6|1.22|0.841|0.835|486.0|483.5|



The path giving the smallest variance in track (20:41 – 00:11 UTC) is for FL 350 and for a 20:41 latitude of -5.74 degrees. The average track for this path (20:41 – 00:11) is 180.0 degrees. Fig. 1 shows the path plotted (lat, lon in degrees) as well as the ground speed and true airspeed as a function of time. 




<!-- Start of picture text -->
Path lon, lat<br>90 92 96 98 100<br>5 GS, TAS<br>-10 500<br>-15 480<br>470<br>-20 460<br>-25 450<br>-440<br>-30 430<br>420<br>-35 -1.5 0.5 1.5 2.5 3.5 4.5<br><!-- End of picture text -->

_Figure 1: Path (left) and ground speed (right, blue), true airspeed (right, red) for FL 350 and variance(track) minimized. Time in hours after 19:41 UTC and speeds in knots._ 

Inspired on this path, a 180 degrees TT path at FL350 and at a longitude of 93.52 degrees east has been “back-fitted” to the BTO and BFO data. Details of this path and the BTO and BFO residuals (BTORs, BFORs) are given in table 2. The fit has been optimized with respect to the 20:41 – 00:11 BTO data by changing the initial latitude only. 

_Table 2: Fitting a 180 degrees TT path (FL350, 93.52 degrees east) to the BTO and BFO data (optimized for 20:41 – 00:11)_ 

|**Time (UTC)**|**_Lat_**<br>**[degrees]**|**_Lon_**<br>**[degrees]**|**BTOR**<br>**[µs]**|**BFOR**<br>**[Hz]**|**Geom.**<br>**Altitude****_h_**<br>**[m]**|
|---|---|---|---|---|---|
|19:41|2.439|93.52|-103.2|-7.5|11262|
|20:41|-5.743|93.52|-9.9|-1.2|11266|
|21:41|-13.920|93.52|29.6|-2.7|11285|
|22:41|-21.902|93.52|-16.1|-4.2|11293|
|00:11|-33.504|93.52|-1.6|-1.3|11047|
|00:19|-34.552|93.52|11.4||11030|
|Mean 20:41-<br>00:11|||1.3|-2.3||
|RMS 20:41 –<br>00:11|||17.6|2.6||
|SD 20:41 –<br>00:11(σN-1)|||20.2|1.4||



From table 2 it is clear that there is a large BTOR for 19:41 which is due to the fact that the 19:41 “arc” is located more to the east on the particular latitude. This is also indicated by the curvature in the northern part of the path shown in fig. 1. In combination with the relative large BFOR this could suggest that between 19:41 and 20:41 there was still some maneuvering ongoing, and MH370 was not yet flying at a constant FL and/or in a 180 degrees CTT, LRC mode. 


### **4. Discussion and Conclusions** 

The BTO measurement noise for R1200 messages (like those considered between 19:41 to 00:11) has been shown to be near Gaussian in nature with SD = 29 µs [4]. The mean BTOR (1.3 µs) is well within the uncertainty range for the sample mean (SD / SQRT(N)) [5]. In the case of table 2 a SDN-1 of 20.2 µs has been found (-30%). For a sample with relative small _N_ , the fractional uncertainty in the estimate for SD can be significant and is indicated by 1 / SQRT(2(N-1)) [5], which amounts to 41 % for _N_ = 4. This indicates that the path of table 2 fits reasonably well to the expected distribution for the BTOR. Possibly, the path has been slightly “over-fitted”. The low value for SDN-1 suggest that other valid paths could exist, nearby in the parameter space. An explanation for the relative large BFOR and BTOR for 19:41 could be that MH370 was in fact flying slower (and lower) and at a different position (more to the south) than indicated in table 2. While the 93.52 degrees east path (for LRC, CTT 180 degrees at FL350) shows an excellent fit to the BTO and BFO data, it cannot be excluded that applying the same procedure to other speed and navigation modes would result in other “best fit” solutions well consistent with the data. Other speed / thrust modes to consider are at least constant _M_ and ECON (CI52); other navigational modes to be considered are constant magnetic track (CMT), magnetic heading (CMH), true heading (CTH) as well as (great circle) navigation by waypoints. To follow a similar procedure for other navigational modes, the starting latitude should be varied as to straighten a path in coordinates “distorted” by magnetic declination and/or wind field. Future work will also consider the great circle path suggested by “Case C” in ref. [2] (ISBIX – BEBIM – EKUTA) indicating a 00:19 latitude around 33.7 degrees south. 

The currently obtained “best fit” path indicates a crash location in the vicinity of the 7<sup>th</sup> arc around latitude 34.5 degrees south. Note that is in the center of the area of high interest indicated in the summary of the “First Principle” Review meeting [6]. Also, it is close to the latitude indicated by Godfrey et al. [7]. The author would advise to at least carefully (re)check the (meta)data of the “towed” sonar scan in this area, and possibly follow up with a new scan in case there is a reasonable probability that the debris field was missed in a previous scan. 

### **5. References** 

[1] Niels Tas, “Straight path solutions derived from the MH370 “Inmarsat” data (v0.9)”, October 10<sup>th</sup> 2017, https://www.dropbox.com/s/0vt9unc8y0znwj3/Straight%20path_V0_9.pdf?dl=0 

[2] Niels Tas, “MH370 path reconstruction based on polynomial interpolation of BTO and BFO derived data, v.1.5”, August 3<sup>rd</sup> 2019 

<u>https://www.dropbox.com/s/mzclfjn5knhqb7b/WGS84_LRC_TT_report_v1_5.pdf?dl=0</u> 

[3] Bobby Ulich, “MH370 Weather Data” (07/02/2017), 

<u>https://drive.google.com/file/d/0BzOIIFNlx2aUcEY5YkJtY0lpckE/view</u> 

[4] Samuel Davey et al. “Bayesian Methods in the Search for MH370”, November 30<sup>th</sup> 2015, prepublication draft. 

[5] John R. Taylor, “An Introduction to Error Analysis”, 2<sup>nd</sup> edition (1997), University Science Books, Mill Valley, CA, USA. 

[6] ATSB Transport Safety Report (20 December 2016)  “MH370 – First Principles Review”, <u>https://www.atsb.gov.au/media/5772107/ae2014054_final-first-principles-report.pdf</u> 


[7] Richard Godfrey, Bobby Ulich, Victor Iannello, “Blowin’ in the Wind, Scanning the Southern Indian Ocean for MH370”, (24 June 2019), https://www.dropbox.com/s/9rpcnslz9g4izet/201906- <u>30%20Blowing%20in%20the%20Wind%20%20Scanning%20the%20Southern%20Indian%20Ocean%20for %20MH370.pdf?dl=0</u> 

### **Appendix:** 

### **Paths having mimimum var(track) [20:41 – 00:11] found for each FL; Track (lat, lon) and GS, TAS vs. time** 

### _FL310_ 



<!-- Start of picture text -->
Path lon, lat<br>0<br>90 92 96 98 100<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br><!-- End of picture text -->



<!-- Start of picture text -->
GS, TAS<br>500<br>490<br>480<br>460<br>450<br>440<br>430<br>420<br>-1.5 -0.5 0.5 1.5 2.5 3.5 4.5<br><!-- End of picture text -->

### _FL330_ 



<!-- Start of picture text -->
Path lon, lat<br>90 92 96 98 100<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br><!-- End of picture text -->



<!-- Start of picture text -->
GS, TAS<br>500<br>490<br>470<br>460<br>450<br>440<br>430<br>420<br>-1.5 -0.5 0.5 1.5 2.5 3.5 4.5<br><!-- End of picture text -->


### _FL350_ 



<!-- Start of picture text -->
Path lat, lon<br>90 92 96 98 100<br>-5<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br><!-- End of picture text -->



<!-- Start of picture text -->
GS, TAS<br>500<br>480<br>470<br>460<br>450<br>440<br>430<br>420<br>-1.5 -0.5 0.5 1.5 2.5 3.5 4.5<br><!-- End of picture text -->

### _FL370_ 



<!-- Start of picture text -->
Path lon, lat<br>0<br>90 92 96 98 100<br>-5<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br><!-- End of picture text -->



<!-- Start of picture text -->
GS, TAS<br>500<br>470<br>460<br>450<br>440<br>430<br>420<br>-1.5 -0.5 0.5 1.5 2.5 3.5 4.5<br><!-- End of picture text -->

### _FL390_ 



<!-- Start of picture text -->
Path lon, lat<br>0<br>90 92 96 98 100<br>5<br>-10<br>-15<br>-20<br>-25<br>-30<br>-35<br><!-- End of picture text -->



<!-- Start of picture text -->
GS, TAS<br>500<br>490<br>470<br>460<br>450<br>440<br>430<br>420<br>-1.5 -0.5 0.5 1.5 2.5 3.5 4.5<br><!-- End of picture text -->

