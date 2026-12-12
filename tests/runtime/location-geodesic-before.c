#include <math.h>
#include <stdio.h>

static double legacy_distance_km(double lon1, double lat1, double lon2, double lat2)
{
    const double flattening = 1.0 / 298.257223563;
    const double equatorial_radius_km = 6378.137;
    const double degrees = M_PI / 180.0;
    const double F = (lat1 + lat2) * 0.5 * degrees;
    const double G = (lat1 - lat2) * 0.5 * degrees;
    const double L = (lon1 - lon2) * 0.5 * degrees;
    const double sinG = sin(G), cosG = cos(G), sinF = sin(F), cosF = cos(F);
    const double sinL = sin(L), cosL = cos(L);
    const double S = sinG*sinG*cosL*cosL + cosF*cosF*sinL*sinL;
    const double C = cosG*cosG*cosL*cosL + sinF*sinF*sinL*sinL;
    const double omega = atan(sqrt(S/C));
    const double R = sqrt(S*C)/omega;
    const double H1 = (3.0*R - 1.0)/(2.0*C);
    const double H2 = (3.0*R + 1.0)/(2.0*S);
    const double distance = 2.0*omega*equatorial_radius_km;
    return distance*(1.0 + flattening*(H1*sinF*sinF*cosG*cosG - H2*cosF*cosF*sinG*sinG));
}

int main(void)
{
    printf("(0, 0) to (179.9, 0): %.6f km; reference 20003.008422 km\n",
           legacy_distance_km(0.0, 0.0, 179.9, 0.0));
    printf("(0, -0.1) to (179.999, 0.1): %.6f km; reference 20003.931366 km\n",
           legacy_distance_km(0.0, -0.1, 179.999, 0.1));
    printf("(0, 45) to (179.99, -45): %.6f km; reference 20003.922228 km\n",
           legacy_distance_km(0.0, 45.0, 179.99, -45.0));
    return 0;
}
