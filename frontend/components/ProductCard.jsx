import { Link } from "react-router-dom";

function ProductList({ product }) {
  const BASE_URL = import.meta.env.VITE_DJANGO_BASE_URL;
  return (
    <Link to={`/product/${product.id}`}>
      <div className="bg-white rounded-xl shadow-md hover:shadow-lg transition-transform p-4 cursor-pointer">
        <div className="bg-white rounded-xl shadow-md hover ">
          <img
            src={`${BASE_URL}${product.image}`}
            alt={product.name}
            className="w-full h-56 object-cover rounded-lg mb-4"
          />
          <h2 className="text-xl font-semibold text-gray-800 truncate">
            {product.name}
          </h2>
          <p className="text-lg font-medium">${product.price}</p>
        </div>
      </div>
    </Link>
  );
}
export default ProductList;
