# **Deriving Net L band Propagation Delay and Range from BTO Values** 

# **Michael L. Exner May 28, 2014** 

For Net L band delay, define the following terms: 

- TD_C= delay on C band link at time T 

- TD_L = delay on L band link at time T 

- BTO = Burst Time Offset as defined by Inmarsat 

- K = sum of all bias terms, including GES TX bias, outbound Transponder bias, AES bias, inbound Transponder bias, and GES Receiver bias. (a constant derived from ground truth at 16:00-16:28) 

Then BTO=2*TD_C + 2*TD_L + K 

Then K = BTO - 2*(TD_C +TD_L) where TD_C and TD_L are calculated for BTO times during the calibration period using STK to calculate the range, from which delay is computed. Once K is known from the calibration, 

TD_L = (BTO-2*TD_C - K)/2, where TD_C is calculated with STK for each record 

Range = TD_L * C, where C = 299,792,458 m/s 

