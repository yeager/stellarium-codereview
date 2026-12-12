#include "geodesic.h"
#include <math.h>
#include <stdio.h>

struct test_case
{
    double lat1;
    double lon1;
    double lat2;
    double lon2;
    double expected_km;
    const char *name;
};

int main(void)
{
    const struct test_case cases[] = {
        {0.0, 0.0, 0.0, 179.9, 20003.00842150941, "equatorial near-antipode"},
        {30.0, 0.0, -30.0, 179.9, 20003.00842150941, "mid-latitude near-antipode"},
        {-0.1, 0.0, 0.1, 179.999, 20003.93136632067, "near-exact antipode"},
        {45.0, 0.0, -45.0, 179.99, 20003.92222814904, "oblique near-antipode"},
        {18.0, 59.0, 18.1, 59.0, 11.068095994410845, "ordinary short distance"}
    };
    struct geod_geodesic earth;
    geod_init(&earth, 6378.137, 1.0 / 298.257223563);

    int failed = 0;
    for (unsigned int i = 0; i < sizeof(cases) / sizeof(cases[0]); ++i)
    {
        double distance_km;
        geod_inverse(&earth, cases[i].lat1, cases[i].lon1,
                     cases[i].lat2, cases[i].lon2, &distance_km, 0, 0);
        printf("%s: %.9f km (expected %.9f)\n",
               cases[i].name, distance_km, cases[i].expected_km);
        if (!isfinite(distance_km) || fabs(distance_km - cases[i].expected_km) > 1e-6)
            failed = 1;
    }
    return failed;
}
