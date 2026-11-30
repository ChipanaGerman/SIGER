/**
 * @file Vehiculo.cpp
 * @brief Implementación de la clase base abstracta Vehiculo.
 */
#include "Vehiculo.h"
#include <sstream>

namespace siger {

Vehiculo::Vehiculo(const std::string& id,
                   const std::string& placa,
                   double capacidadKg,
                   double velocidadKmh,
                   double capacidadVolumenM3)
    : m_id(id)
    , m_placa(placa)
    , m_capacidadKg(capacidadKg)
    , m_velocidadKmh(velocidadKmh)
    , m_capacidadVolumenM3(capacidadVolumenM3)
{}

std::string Vehiculo::getDescripcion() const {
    std::ostringstream oss;
    oss << getTipo()
        << " [" << m_placa << "]"
        << " Cap:" << m_capacidadKg << "kg / " << m_capacidadVolumenM3 << "m³"
        << " Vel:" << m_velocidadKmh << "km/h";
    return oss.str();
}

bool Vehiculo::puedeCargar(double pesoKg) const {
    return puedeCargar(pesoKg, 0.0);
}

bool Vehiculo::puedeCargar(double pesoKg, double volumenM3) const {
    if (pesoKg <= 0.0 || pesoKg > m_capacidadKg) {
        return false;
    }
    if (volumenM3 > 0.0 && volumenM3 > m_capacidadVolumenM3) {
        return false;
    }
    return true;
}

} // namespace siger
