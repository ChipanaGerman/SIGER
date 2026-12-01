#pragma once
/**
 * @file Dron.h
 * @brief Vehículo aéreo no tripulado (Dron) para entregas urgentes de bajo peso.
 *
 * Demuestra: Principio Open-Closed (OCP), polimorfismo, extensión del dominio
 * sin modificar clases existentes.
 */
#include "Vehiculo.h"

namespace siger {

class Dron : public Vehiculo {
public:
    /**
     * @param id                 Identificador único.
     * @param placa              Código de matrícula aérea / serie.
     * @param capacidadKg        Capacidad máxima en kg (default 3.0 kg).
     * @param capacidadVolumenM3 Capacidad máxima en m³ (default 0.008 m³ = 8 Litros).
     * @param altitudVueloM      Altitud de crucero estándar en metros (default 80 m).
     * @param bateriaPct         Nivel de batería inicial (0 - 100%).
     */
    Dron(const std::string& id,
         const std::string& placa,
         double capacidadKg = 3.0,
         double capacidadVolumenM3 = 0.008,
         double altitudVueloM = 80.0,
         int bateriaPct = 100);

    double      calcularCosto(double distanciaKm, double pesoKg) const override;
    std::string getTipo()                                        const override;
    double      calcularTiempoEntrega(double distanciaKm)        const override;
    std::string getDescripcion()                                 const override;

    // Métodos específicos de vehículos aéreos no tripulados
    [[nodiscard]] double getAltitudVueloM() const { return m_altitudVueloM; }
    void setAltitudVueloM(double altitud) { m_altitudVueloM = altitud; }

    [[nodiscard]] int getBateriaPct() const { return m_bateriaPct; }
    void setBateriaPct(int pct) { m_bateriaPct = std::max(0, std::min(100, pct)); }

private:
    double m_altitudVueloM{80.0};
    int    m_bateriaPct{100};

    // Tarifa base de despegue y telemetría aérea (S/.)
    static constexpr double CARGO_DESPEGUE = 2.00;
    // Tarifa por km en línea aérea recta (S/. por km)
    static constexpr double TARIFA_KM = 0.60;
    // Recargo por kg adicional para compensar consumo de propulsión
    static constexpr double RECARGO_KG = 0.40;
};

} // namespace siger
