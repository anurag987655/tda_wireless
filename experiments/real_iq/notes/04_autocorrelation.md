# Research Question: 

How does the temporal depenedence differ betwee Nojamming, Sine, and Gaussian interference conditions?


## Motivation 

Understanding the optimal value of (tau) allows us to construct delay-cordinate embedding for topological data analysis. Autocorrelation provides an way to investigate this relationship. 

## Experiment configuration: 

| Parameter | Value |
|---|---:|
| Recording | w27.mat |
| Sampling rate | 1 MSps |
| Window size | 100,000 samples |
| Window offset | 20,000,000 |
| Maximum lag | 500 |
| Signal representation | Complex I/Q |

## Results: 

![Nojamming autocorrelation](../results/figures/Nojamming_autocorrelation.png)

*Figure 1: Autocorrelation magnitude for the Nojamming recording.*

![Sine autocorrelation](../results/figures/Sine_autocorrelation.png)

*Figure 2: Autocorrelation magnitude for the Sine recording.*

![Gaussian autocorrelation](../results/figures/Gaussian_autocorrelation.png)

*Figure 3: Autocorrelation magnitude for the Gaussian recording.*


## Numerical Comparision: 

| Lag | Nojamming | Sine | Gaussian |
|---:|---:|---:|---:|
| 1 | 0.02108 | 0.16631 | 0.00873 |
| 8 | 0.49980 | 0.58060 | 0.43754 |
| 16 | 0.50133 | 0.57734 | 0.43822 |
| 64 | 0.51414 | 0.57812 | 0.43874 |
| 128 | 0.53095 | 0.58404 | 0.43212 |

## Initial observation: 

- Sine exhibit higher autocorrelation at several ordinary lag.
- All three conditions show a recurring structure at multiple of 8. 
- Caussian and Nojamming show similarl pattern at several selected lags. 

## Limitation and next step: 

- Only one recording has been examined 

## Next Experiment: 
Repeat the analysis across multiple windows to determine whether these pattern are consistent. 

## Objective 

Examine four windows from each conditions:

| Window | Starting sample |
|---|---:|
| 1 | 10,000,000 |
| 2 | 20,000,000 |
| 3 | 30,000,000 |
| 4 | 40,000,000 |

## Observation 
condition,offset,mean_acf_1_100,mean_acf_101_500,acf_8,acf_64,acf_128
Nojamming,10000000,0.03628928929785174,0.02098986620989823,0.49935434976007387,0.5144430948865323,0.5312225276924589
Nojamming,20000000,0.03672758590756887,0.02129804921165931,0.49979799289524374,0.5141425377706553,0.5309541715090739
Nojamming,30000000,0.03656136914863313,0.021147421595692474,0.4996099779129613,0.5144788564627755,0.5309373706578598
Nojamming,40000000,0.03668186275368267,0.021153630269306233,0.4994734706209785,0.5144026856428445,0.5311837602666052
Sine,10000000,0.1910153317811386,0.170611148433124,0.5813240082702105,0.5785371026210242,0.5815980104434011
Sine,20000000,0.18754132058775672,0.16784748758746626,0.5805971339727719,0.5781246540425171,0.5840351978341741
Sine,30000000,0.17851457862956002,0.1596249246263914,0.5765065546536938,0.5755335224158804,0.582377562489121
Sine,40000000,0.18875411319438476,0.16883055674698547,0.5807780145389878,0.5776593497658786,0.5824372871705166
Gaussian,10000000,0.034014982170689746,0.01949554353283431,0.43717777843354455,0.44185123863671427,0.4365530871501581
Gaussian,20000000,0.032846301748217815,0.01957495148157089,0.4375415386665537,0.4387432971644428,0.4321223117027856
Gaussian,30000000,0.03390557571968158,0.019679749546070956,0.43776738414625543,0.44248405424134835,0.4384914737311088
Gaussian,40000000,0.034692044401196546,0.020043052201200836,0.44013503091981426,0.4452038825666906,0.4460043866743314

## Conclusion 
Autocorrelation analysis across four windows of recording w27.mat revealed consistent differences between interference conditions. Sine interference exhibited substantially higher normalized autocorrelation magnitude across both short and longer lag ranges. Nojamming and Gaussian conditions showed comparatively low average values. A recurring structure around multiples of eight samples was observed across all three conditions, suggesting that this structure is not exclusive to Sine interference. These findings establish within-recording consistency but do not establish generalization across different recording configurations or identify the physical origin of the observed patterns.


