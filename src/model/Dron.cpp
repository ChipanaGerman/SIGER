/**
 * @file Dron.cpp
 * @brief Implementación de la clase Dron (Vehículo Aéreo No Tripulado).
 */
#include "Dron.h"
#include <sstream>
#include <algorithm>

namespace siger {

Dron::Dron(const std::string& id,
           const std::string& placa,
           double capacidadKg,
           double capacidadVolumenM3,
           double altitudVueloM,
           int bateriaPct)
    : Vehiculo(id, placa, capacidadKg, 80.0, capacidadVolumenM3) // 80 km/h velocidad aérea de crucero
    , m_altitudVueloM(altitudVueloM)
    , m_bateriaPct(std::max(0, std::min(100, bateriaPct)))
{}

double Dron::calcularCosto(double distanciaKm, double pesoKg) const {
    double costo = CARGO_DESPEGUE + (distanciaKm * TARIFA_KM);
    // Consumo extra por payload mayor a 1.0 kg
    double pesoExtra = std::max(0.0, pesoKg - 1.0);
    costo += pesoExtra * RECARGO_KG;
    return costo;
}

std::string Dron::getTipo() const {
    return "Dron";
}

double Dron::calcularTiempoEntrega(double distanciaKm) const {
    // Vuelo aéreo directo sin semáforos ni congestión: tiempo (minutos) = dist / vel * 60
    return (distanciaKm / m_velocidadKmh) * 60.0;
}

std::string Dron::getDescripcion() const {
    std::ostringstream oss;
    oss << "🛸 Dron [" << m_placa << "]"
        << " | Cap: " << m_capacidadKg << " kg / " << m_capacidadVolumenM3 << " m³"
        << " | Alt: " << m_altitudVueloM << " m"
        << " | Bat: " << m_bateriaPct << "%"
        << " | Vel: " << m_velocidadKmh << " km/h";
    return oss.str();
}

} // namespace siger
