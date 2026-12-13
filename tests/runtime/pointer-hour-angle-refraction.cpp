#include "RefractionExtinction.hpp"
#include <cmath>
#include <cstdio>

int main()
{
    const double geometricAltitude = 1.0 * M_PI / 180.0;
    Vec3d geometric(std::cos(geometricAltitude), 0.0, std::sin(geometricAltitude));
    Vec3d apparent = geometric;
    Refraction refraction;
    refraction.forward(apparent);
    const double actualInputDec = std::asin(apparent[2] / apparent.norm());
    const double expectedDec = std::asin(geometric[2] / geometric.norm());
    const double errorArcmin = (actualInputDec - expectedDec) * 180.0 / M_PI * 60.0;
    std::printf("At geometric altitude 1 deg, the current apparent-to-unrefracted chain shifts declination by %.2f arcmin.\n", errorArcmin);
    return errorArcmin > 10.0 ? 0 : 1;
}
